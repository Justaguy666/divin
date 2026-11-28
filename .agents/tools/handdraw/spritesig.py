#!/usr/bin/env python3
"""spritesig - fast duplicate / look-alike check for every creature sheet (Khoi 27 Nov 2026).

Each sheet's frame 0 gets a SIGNATURE once (cached by path + mtime + size, so a re-run only reads new or changed sheets):
  exact   sha1 of the frame-0 pixels                                      -> byte-identical sprites
  native  the silhouette at its TRUE pixel size (cropped to its box): a copied build shares its pixel geometry, so two
          sprites are laid over each other (best of +-2 px shifts) and their overlap (IoU) measured - a recoloured copy
          scores ~.85+, two different species of the same family drawn separately ~.6
  mask    the silhouette fitted (aspect kept) into 32x16 = 512 bits - only a fast pre-filter
  pattern a 256-bit difference hash of the RANK-normalised lightness inside the silhouette - the drawn structure (bands,
          blotches, fins, legs) independent of colour and brightness
  colour  mean colour of a 4x2 grid over the silhouette (24 numbers)
All pairs are pre-filtered at once with matrix products (box size, coarse mask overlap) in row blocks, and only the survivors
get the exact native overlap: ~500 sheets take about a second, 10 000 a few seconds - no one-by-one search.
Classes (most severe first):
  EXACT  identical frame 0
  COPY   same pixel silhouette, same pattern, same colours               (native >= .90, pattern >= .85, colour <= 22)
  BUILD  same body AND the same thin parts (legs, fins, tail) at true size: a reused build      (build >= .75)
  LOOK   shares much of its build - same family drawn alike, or a partly reused build; look   (build >= .62)
NAMES: the same binomial (README tables) or the same species stem in two biomes.
usage:
  python3 spritesig.py                      all installed sheets + pending (_out sheets of species not installed yet)
  python3 spritesig.py --only hs_           only pairs that involve sheets whose name starts with hs_ (a new batch)
  python3 spritesig.py --board out.png      also draw the flagged pairs side by side
  python3 spritesig.py --prefer-out         use the _out sheet where one exists (redraws of installed species, before installing)
  python3 spritesig.py --min LOOK           the lowest class to list (EXACT / COPY / BUILD / LOOK)"""
import os, re, sys, json, glob, hashlib, argparse
import numpy as np
from PIL import Image

HD = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HD, '..', '..', '..'))
CACHE = os.path.join(HD, '_out', '_spritesig_cache.json'); SIGV = 3
RX = re.compile(r'^(.+?)_(swim|move)_(\d+)x(\d+)_4f\.png$')
MW, MH = 32, 16
CLS = ['EXACT', 'COPY', 'BUILD', 'LOOK']
PAIRS = {}
BUILD_AT, LOOK_AT = .75, .62                                                       # build score = (whole + thin IoU) / 2


def sheets(prefer_out=False):
    inst = sorted(glob.glob(os.path.join(ROOT, 'assets', 'creatures', '*', '*', '*_4f.png')))
    if prefer_out:                                                                    # redraws not installed yet: the _out version
        inst = [os.path.join(HD, '_out', os.path.basename(p)) if os.path.exists(os.path.join(HD, '_out', os.path.basename(p))) else p
                for p in inst]
    names = {os.path.basename(p) for p in inst}; stems = {RX.match(os.path.basename(p)).group(1) for p in inst if RX.match(os.path.basename(p))}
    pend = []
    for p in sorted(glob.glob(os.path.join(HD, '_out', '*_4f.png'))):
        n = os.path.basename(p); m = RX.match(n)
        if m and n not in names and m.group(1) not in stems: pend.append(p)          # species not installed under any size
    return [(p, 'game') for p in inst] + [(p, 'pending') for p in pend]


def signature(path):
    n = os.path.basename(path); m = RX.match(n); w, h = int(m.group(3)), int(m.group(4))
    im = Image.open(path).convert('RGBA').crop((0, 0, w, h)); a = np.array(im)
    sha = hashlib.sha1(a.tobytes()).hexdigest()
    bb = im.getbbox() or (0, 0, w, h); c = im.crop(bb); cw, ch = c.size
    k = min(MW / cw, MH / ch); nw, nh = max(1, round(cw * k)), max(1, round(ch * k))
    c = c.resize((nw, nh), Image.BOX); can = Image.new('RGBA', (MW, MH), (0, 0, 0, 0)); can.paste(c, ((MW - nw) // 2, (MH - nh) // 2))
    A = np.array(can).astype(float); mask = A[..., 3] > 127
    lum = 0.3 * A[..., 0] + 0.59 * A[..., 1] + 0.11 * A[..., 2]
    if mask.any():                                                                    # rank-normalise inside the silhouette
        v = lum[mask]; r = np.argsort(np.argsort(v)) / max(1, len(v) - 1); L = np.full(lum.shape, 0.5); L[mask] = r
    else: L = np.zeros(lum.shape)
    Ls = np.array(Image.fromarray((L * 255).astype(np.uint8)).resize((17, 9), Image.BOX)).astype(float)
    bits = np.concatenate([(Ls[:8, 1:] > Ls[:8, :-1]).ravel(), (Ls[1:, :16] > Ls[:-1, :16]).ravel()])   # 128 + 128
    col = []
    for gy in range(2):
        for gx in range(4):
            sl = (slice(gy * 8, gy * 8 + 8), slice(gx * 8, gx * 8 + 8)); mm = mask[sl]
            col += list(A[sl][mm][:, :3].mean(0)) if mm.any() else [0.0, 0.0, 0.0]
    nm = a[bb[1]:bb[3], bb[0]:bb[2], 3] > 0
    return dict(sha=sha, nh=int(nm.shape[0]), nw=int(nm.shape[1]), nm=np.packbits(nm.ravel()).tobytes().hex(), mask=np.packbits(mask.ravel()).tobytes().hex(), pat=np.packbits(bits).tobytes().hex(), col=[round(x, 1) for x in col])


def load(paths):
    try: cache = json.load(open(CACHE))
    except Exception: cache = {}
    if cache.get('_v') != SIGV: cache = {'_v': SIGV}
    PAIRS.clear(); PAIRS.update({k: tuple(v) for k, v in cache.get('_pairs', {}).items()})
    out, new = [], 0
    for p, kind in paths:
        st = os.stat(p); key = os.path.relpath(p, ROOT); e = cache.get(key)
        if not e or e['mt'] != st.st_mtime or e['sz'] != st.st_size:
            e = dict(mt=st.st_mtime, sz=st.st_size, **signature(p)); cache[key] = e; new += 1
        out.append((key, kind, e))
    return out, new, cache


def save(cache):
    cache['_pairs'] = PAIRS; os.makedirs(os.path.dirname(CACHE), exist_ok=True); json.dump(cache, open(CACHE, 'w'))


def _native(e):
    return np.unpackbits(np.frombuffer(bytes.fromhex(e['nm']), np.uint8))[:e['nh'] * e['nw']].reshape(e['nh'], e['nw']).astype(bool)


def _sh(M, k):                                                                                     # 4-neighbour erode / dilate
    P = np.pad(M, 1); o = (np.ones_like if k == 'e' else np.zeros_like)(M)
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, 2), (2, 1)):
        q = P[dy:dy + M.shape[0], dx:dx + M.shape[1]]; o = (o & q) if k == 'e' else (o | q)
    return o


def native_iou(A, B, sh=2):
    """overlap of two true-size silhouettes, centred, best of the +-sh px shifts -> (whole IoU, THIN-part IoU).
    The thin parts (what a 1 px opening removes: legs, antennae, fin rays, tail lobes, barbels) tell a reused build apart from
    two separately drawn bodies of the same plain shape: two different crabs share a carapace outline but not their legs."""
    H = max(A.shape[0], B.shape[0]) + 2 * sh; W = max(A.shape[1], B.shape[1]) + 2 * sh
    Ac = np.zeros((H, W), bool); y, x = (H - A.shape[0]) // 2, (W - A.shape[1]) // 2; Ac[y:y + A.shape[0], x:x + A.shape[1]] = A
    best, na = (0.0, 0.0), A.sum(); tA = Ac & ~_sh(_sh(Ac, 'e'), 'd')
    for dy in range(-sh, sh + 1):
        for dx in range(-sh, sh + 1):
            Bc = np.zeros((H, W), bool); y, x = (H - B.shape[0]) // 2 + dy, (W - B.shape[1]) // 2 + dx
            Bc[y:y + B.shape[0], x:x + B.shape[1]] = B
            it = (Ac & Bc).sum(); iou = it / (na + B.sum() - it)
            if iou > best[0]:
                tB = Bc & ~_sh(_sh(Bc, 'e'), 'd'); u = (tA | tB).sum()
                best = (float(iou), float((tA & tB).sum() / u) if u else 0.0)
    return best


def compare(items, only=None, block=1024):
    n = len(items)
    M = np.array([np.unpackbits(np.frombuffer(bytes.fromhex(e['mask']), np.uint8))[:MW * MH] for _, _, e in items], np.float32)
    Mc = M.reshape(n, MH // 2, 2, MW // 2, 2).max((2, 4)).reshape(n, -1)                              # coarse 16x8, for the pre-filter
    P = np.array([np.unpackbits(np.frombuffer(bytes.fromhex(e['pat']), np.uint8)) for _, _, e in items], np.float32)
    Cc = np.array([e['col'] for _, _, e in items], np.float32); Sc = Mc.sum(1)
    hw = np.array([(e['nh'], e['nw']) for _, _, e in items], np.float32)
    sha = [e['sha'] for _, _, e in items]
    sel = np.array([only is None or os.path.basename(k).startswith(only) for k, _, _ in items])
    nat = {}; res = []
    for i0 in range(0, n, block):
        i1 = min(n, i0 + block)
        inter = Mc[i0:i1] @ Mc.T; ciou = inter / np.maximum(1, Sc[i0:i1, None] + Sc[None] - inter)
        ham = P[i0:i1] @ (1 - P).T + (1 - P[i0:i1]) @ P.T; pat = 1 - ham / P.shape[1]
        cd = np.abs(Cc[i0:i1, None, :] - Cc[None]).mean(-1)
        dh = np.abs(hw[i0:i1, None, 0] - hw[None, :, 0]); dw = np.abs(hw[i0:i1, None, 1] - hw[None, :, 1])
        cand = (ciou >= .70) & (dh <= 4) & (dw <= np.maximum(4, 0.15 * hw[None, :, 1]))
        cand |= np.array([[sha[i0 + a] == sha[b] for b in range(n)] for a in range(i1 - i0)]) if n * (i1 - i0) <= 4e6 else False
        for ii, j in zip(*np.nonzero(cand)):
            i = i0 + ii
            if j <= i or not (sel[i] or sel[j]): continue
            pt, c = pat[ii, j], cd[ii, j]
            if sha[i] == sha[j]: res.append((0, -2.0, items[i][0], items[j][0], 1.0, 1.0, 1.0, 0.0)); continue
            pk = sha[i] + sha[j] if sha[i] < sha[j] else sha[j] + sha[i]                          # pair results cached by content
            if pk in PAIRS: s, th = PAIRS[pk]
            else:
                for q in (i, j):
                    if q not in nat: nat[q] = _native(items[q][2])
                s, th = native_iou(nat[i], nat[j]); PAIRS[pk] = (round(s, 4), round(th, 4))
            bd = (s + th) / 2
            if s >= .90 and th >= .80 and pt >= .85 and c <= 22: k = 1
            elif bd >= BUILD_AT: k = 2
            elif bd >= LOOK_AT: k = 3
            else: continue
            res.append((k, -bd - pt / 10, items[i][0], items[j][0], s, th, float(pt), float(c)))
    res.sort(); return res


def names(items):
    """same binomial in two biome READMEs, or the same species stem installed in two biomes"""
    bino = {}
    for r in glob.glob(os.path.join(ROOT, 'assets', 'creatures', '*', '*', 'README*.md')):
        bio = os.path.basename(os.path.dirname(r))
        for b in re.findall(r'\*([A-Z][a-z]+ [a-z]{3,})\*', open(r, encoding='utf-8').read()): bino.setdefault(b, set()).add(bio)
    stems = {}
    for k, _, _ in items:
        m = RX.match(os.path.basename(k))
        if m: pre, _, stem = m.group(1).partition('_'); stems.setdefault(stem, set()).add(pre)
    return ([(b, sorted(s)) for b, s in sorted(bino.items()) if len(s) > 1], [(t, sorted(s)) for t, s in sorted(stems.items()) if len(s) > 1])


def board(res, out, S=4, maxn=80, cols=2):
    from PIL import ImageDraw
    def tile(k):
        p = os.path.join(ROOT, k); m = RX.match(os.path.basename(p)); w, h = int(m.group(3)), int(m.group(4))
        a = Image.open(p).convert('RGBA').crop((0, 0, w, h)); t = Image.new('RGBA', (w + 2, h + 2), (40, 150, 160, 255)); t.alpha_composite(a, (1, 1))
        return t.convert('RGB').resize(((w + 2) * S, (h + 2) * S), Image.NEAREST)
    rows = []
    for k, _, a, b, s, th, pt, c in res[:maxn]:
        ta, tb = tile(a), tile(b)
        r = Image.new('RGB', (max(560, ta.width + tb.width + 30), max(ta.height, tb.height) + 30), (36, 36, 36)); d = ImageDraw.Draw(r)
        d.text((4, 1), '%s  build %.2f (whole %.2f, thin %.2f)  pattern %.2f  colour %d' % (CLS[k], (s + th) / 2, s, th, pt, c),
               fill=(255, 120, 120) if k < 2 else (255, 230, 120))
        d.text((4, 14), '%s  |  %s' % (os.path.basename(a)[:-7], os.path.basename(b)[:-7]), fill=(220, 220, 220))
        r.paste(ta, (4, 28)); r.paste(tb, (ta.width + 24, 28)); rows.append(r)
    if not rows: return
    W = max(r.width for r in rows); lines = [rows[i:i + cols] for i in range(0, len(rows), cols)]
    o = Image.new('RGB', (cols * (W + 6), sum(max(r.height for r in ln) + 4 for ln in lines)), (24, 24, 24)); y = 0
    for ln in lines:
        for jj, r in enumerate(ln): o.paste(r, (jj * (W + 6), y))
        y += max(r.height for r in ln) + 4
    o.save(out)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--only'); ap.add_argument('--board'); ap.add_argument('--min', default='LOOK')
    ap.add_argument('--top', type=int, default=200); ap.add_argument('--prefer-out', action='store_true'); g = ap.parse_args()
    import time; t0 = time.time()
    items, new, cache = load(sheets(g.prefer_out)); t1 = time.time()
    res = [r for r in compare(items, g.only) if r[0] <= CLS.index(g.min)]; t2 = time.time(); save(cache)
    print('%d sheets (%d pending), %d new signatures (+ cache) in %.2fs, all pairs in %.2fs' % (len(items), sum(k == 'pending' for _, k, _ in items), new, t1 - t0, t2 - t1))
    for c in range(4): print('  %-5s %d' % (CLS[c], sum(r[0] == c for r in res)))
    for k, _, a, b, s, th, pt, c in res[:g.top]:
        print('%-5s build %.2f (whole %.2f thin %.2f) pattern %.2f colour %5.1f  %s | %s' % (CLS[k], (s + th) / 2, s, th, pt, c,
              os.path.basename(a)[:-7], os.path.basename(b)[:-7]))
    bi, st = names(items)
    for b, s in bi: print('NAME  same species %-30s in %s' % (b, ', '.join(s)))
    for t, s in st: print('NAME  same stem    %-30s in %s' % (t, ', '.join(s)))
    if g.board: board(res, g.board); print('board ->', g.board)
