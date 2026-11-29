"""fincheck - what fins does each sprite actually show? (Khoi 29 Nov 2026: a payara drawn with a thin anal strip instead of its
big fan; check every species for missing or wrong fins.)
Reads frame 0 of each sheet: body = opaque pixels (alpha >= 250), fins = translucent pixels (0 < alpha < 250, the house fin
alpha).  The head is on the right.  Reports, per sheet:
  dorsal   runs of fin pixels standing above the back (count, each: u-span from tail 0 to head 1, height); a short low run near
           the tail is reported as an adipose
  ventral  runs hanging below the belly, by position: anal (u < .45), pelvic (.45-.75), pectoral (> .75)
  caudal   the fin behind the peduncle: length, spread, and the fork depth (how far the trailing edge is cut in at the middle)
           -> forked / emarginate / truncate / rounded / pointed
Then compares with the expected fin set of the species (data/fin_expect.json, filled from the species' real anatomy) and lists
every difference.
usage: python fincheck.py <sheet glob> [--expect]     inventory (and the comparison when --expect)"""
import sys, os, re, glob, json
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.join(HERE, 'data', 'fin_expect.json')


def runs(cols):
    out, cur = [], []
    for x in cols:
        if cur and x != cur[-1] + 1: out.append(cur); cur = []
        cur.append(x)
    if cur: out.append(cur)
    return out


def inventory(path):
    m = re.search(r'_(swim|move)_(\d+)x(\d+)_4f', path); w, h = int(m[2]), int(m[3])
    a = np.array(Image.open(path).convert('RGBA'))[:h, :w, 3]
    body = a >= 250; fin = (a > 0) & (a < 250)
    cols = [x for x in range(w) if body[:, x].sum() >= 2]
    if not cols: return None
    x0, x1 = min(cols), max(cols); L = max(1, x1 - x0)
    top = {x: int(np.argmax(body[:, x])) for x in cols}; bot = {x: int(h - 1 - np.argmax(body[::-1, x])) for x in cols}
    u = lambda x: round((x - x0) / L, 2)
    r = dict(name=os.path.basename(path).split('_swim')[0].split('_move')[0], kind=m[1], w=w, h=h, body_len=L,
             body_depth=max(bot[x] - top[x] + 1 for x in cols))
    # dorsal: fin pixels above the back
    dcols, dh = [], {}
    for x in range(x0 + 1, x1):
        if x not in top: continue
        k = int(fin[:top[x], x].sum())
        if k: dcols.append(x); dh[x] = k
    dr = []
    for rn in runs(dcols):
        hh = max(dh[x] for x in rn)
        if len(rn) == 1 and hh <= 1: continue
        dr.append(dict(u=(u(rn[0]), u(rn[-1])), h=hh))
    r['dorsal'] = dr
    # ventral: fin pixels below the belly
    vcols, vh = [], {}
    for x in range(x0 + 1, x1 + 1):
        if x not in bot: continue
        k = int(fin[bot[x] + 1:, x].sum())
        if k: vcols.append(x); vh[x] = k
    an, pv, pc = [], [], []
    for rn in runs(vcols):
        hh = max(vh[x] for x in rn); c = u((rn[0] + rn[-1]) / 2)
        if len(rn) == 1 and hh <= 1: continue
        d = dict(u=(u(rn[0]), u(rn[-1])), h=hh)
        (an if c < 0.45 else pv if c < 0.75 else pc).append(d)
    r['anal'], r['pelvic'], r['pect_below'] = an, pv, pc
    # caudal: fin pixels behind the peduncle
    cx = [x for x in range(0, x0 + 1) if fin[:, x].any()]
    if cx:
        cl = x0 - min(cx) + 1; ys = np.where(fin[:, :x0 + 1].any(1))[0]; spread = int(ys.max() - ys.min() + 1)
        reach = {}
        for y in ys:
            xs = np.where(fin[y, :x0 + 1])[0]
            if len(xs): reach[int(y)] = int(xs.min())
        yc = (top[x0] + bot[x0]) / 2; mid = [reach[y] for y in reach if abs(y - yc) <= max(1, spread * 0.12)]
        lobes = min(reach.values()); midr = min(mid) if mid else x0
        depth = midr - lobes                                   # how much shorter the middle is than the longest lobe
        outer = [reach[y] for y in reach if abs(y - yc) >= spread * 0.35]
        outer_r = min(outer) if outer else lobes
        shape = ('forked' if depth >= max(2, 0.3 * cl) else 'emarginate' if depth >= 1 and cl >= 5 else
                 'rounded' if outer_r - midr >= 2 else 'pointed' if spread <= 3 else 'truncate')
        r['caudal'] = dict(len=cl, spread=spread, fork=depth, shape=shape)
    else: r['caudal'] = None
    return r


def summary(r):
    d = [x for x in r['dorsal'] if x['u'][1] > 0.05 and (x['h'] >= 2 or x['u'][1] - x['u'][0] >= 0.06)]   # drop tail-lobe overlap and specks
    d.sort(key=lambda x: x['u'][0]); ad = []
    if len(d) >= 2 and d[0]['u'][1] <= 0.32 and d[0]['u'][1] - d[0]['u'][0] <= 0.16 and d[0]['h'] <= 3:
        ad = [d[0]]                                                                   # the rearmost small fin: an adipose
    main = [x for x in d if x not in ad]
    return dict(d=len(main), ad=1 if ad else 0, an=('none' if not r['anal'] else
                ('fan' if max(x['h'] for x in r['anal']) >= 0.35 * r['body_depth'] and max(x['u'][1] - x['u'][0] for x in r['anal']) >= 0.18
                 else 'long' if max(x['u'][1] - x['u'][0] for x in r['anal']) >= 0.3 else 'short')),
                pv=1 if r['pelvic'] else 0, ca=(r['caudal'] or {}).get('shape', 'none'))


DEFAULT = dict(d=1, ad=0, an='short', pv=1, ca=None)


def compare(s, e):
    diffs = []
    wd = e.get('d', 1)
    if wd is not None and s['d'] != wd: diffs.append('dorsal fins %d (expected %d)' % (s['d'], wd))
    wa = e.get('ad', 0)
    if s['ad'] != wa: diffs.append('adipose %s (expected %s)' % (('yes', 'no')[s['ad'] == 0], ('yes', 'no')[wa == 0]))
    an = e.get('an')
    if an in ('long', 'fan') and s['an'] not in ('long', 'fan'): diffs.append('anal %s (expected %s)' % (s['an'], an))
    if an == 'fan' and s['an'] == 'long': diffs.append('anal long but low (expected a tall fan)')
    if an == 'short' and s['an'] == 'none': diffs.append('anal missing')
    if an == 'none' and s['an'] != 'none': diffs.append('anal %s (expected none)' % s['an'])
    pv = e.get('pv')
    if pv is not None and s['pv'] != pv: diffs.append('pelvic %s (expected %s)' % (('yes', 'no')[s['pv'] == 0], ('yes', 'no')[pv == 0]))
    ca = e.get('ca')
    if ca and s['ca'] not in ca: diffs.append('caudal %s (expected %s)' % (s['ca'], '/'.join(ca)))
    return diffs


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    exp = json.load(open(EXP)) if os.path.exists(EXP) else {}
    fs = sorted(set(sum([glob.glob(a) for a in args], [])))
    n_bad = 0
    for f in fs:
        r = inventory(f)
        if r is None: continue
        s = summary(r)
        line = '%-34s d=%d ad=%d an=%-5s pv=%d ca=%-10s' % (r['name'], s['d'], s['ad'], s['an'], s['pv'], s['ca'])
        if '--expect' in sys.argv:
            e = exp.get(r['name'])
            if e is None: e = {'d': None}                                      # a default fish: only the adipose is checked
            if e.get('skip'): continue
            df = compare(s, e)
            if df: n_bad += 1; print(line, '  !!', '; '.join(df), ('  # ' + e['note']) if e.get('note') else '')
        else: print(line, json.dumps(dict(dorsal=r['dorsal'], anal=r['anal'], pelvic=r['pelvic'], caudal=r['caudal'])))
    if '--expect' in sys.argv: print(n_bad, 'sheets differ from the expected fin set')
