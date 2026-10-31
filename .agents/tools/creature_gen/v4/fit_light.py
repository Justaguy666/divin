"""Reference method (Oct 2026): fit each swimmer's light, volume and fins to its own shape-matched reference fish.

  python3 v4/fit_light.py <pre> [names...] [-j N] [--tag ref] [--kind crawl]

--kind crawl fits the bottom fish (Fish with crawl=True) against the refs' crawling fish; part-built crawlers (parts.Crawler) have no
fish body and are skipped.

Starts from the species' settings in params/<pre>.json (or the v4 defaults) and switches on the reference method:
  PILOT_FIT=ref       no water-bracketing gap or hue steer
  PILOT_DARKMAP=1     near-black marks become a dark shade of their hue
  PILOT_FINCLEAN=1    no one-pixel spikes on fin edges and tips
  PILOT_MARKJIT=0.7   mark edges and rhythm wobble a little (organic, like the refs' hand-placed marks)
  PILOT_OLFLOOR=0.16  no outline pixel below L 0.16, even next to black marks (refs: none; added for ms, Oct 2026)
Then it searches tone offset, contrast (TSPANK), light centre / fall-off up / down, back / flank / belly region offsets (REGDL),
end darkening (ENDK) and tone mixing so that, against the 3 nearest-shape ac / bw / pf fish (lib/refprofile.py):
  - the body's top->bottom value profile matches their mean profile, rescaled to their own average contrast (averaging three
    profiles flattens them; the first version fitted that flattened mean and gave bodies about 25% too flat)
  - the top->bottom spread over the whole body and the darkening of the two ends match theirs (round volume, not a cylinder)
  - the body median L stays inside 0.50-0.64, the back row is not darker than -0.15 and the belly rows (7-9 of 10) are not darker
    than the body median (refs: 0 to +0.1; a dark belly is the first thing that reads as 'not the same game')
Finally the fin lightness (FINDL) is moved toward the refs' fin-over-body lightness; front fins lie over the body, so each
candidate is scored with the whole cost on its own render.
Writes the renders to <WORK>/v4_<pre>/<tag>/ and the settings to params/<pre>_<tag>.json (copy over params/<pre>.json after Khoi's
ok, then build_v4.py)."""
import os, sys, json, glob, subprocess
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v4env, tune
import numpy as np
import refprofile as RP
KN = dict(t0=(0.3, -2.5, 2.5), spk=(0.12, 0.6, 1.6), lc=(0.05, 0.24, 0.55), kt=(0.15, 0.1, 1.2), kb=(0.25, 0.4, 2.0), rb=(0.04, -0.14, 0.0),
          rf=(0.04, -0.06, 0.06), rl=(0.04, 0.0, 0.14), ek=(0.12, 0.0, 0.8), dith=(0.3, 0.0, 1.6))
MARKJIT = 0.7
def start_env(pre, name):
    P = os.path.join(v4env.V4, 'params', pre + '.json')
    if os.path.exists(P) and name in json.load(open(P)):
        e = dict(os.environ); e.update(json.load(open(P))[name]['env']); return e
    return tune.env_for(pre, name, dict(tune.START, **tune.FSTART), '-', fins=True)
def apply(e, name, q, findl=None):
    e = dict(e); e.update(PILOT_FIT='ref', PILOT_DARKMAP='1', PILOT_STEER='0')
    e[f'PILOT_FINCLEAN_{name}'] = '1'; e[f'PILOT_OLFLOOR_{name}'] = '0.16'; e[f'PILOT_MARKJIT_{name}'] = f'{MARKJIT:.2f}'
    e[f'PILOT_TONE0_{name}'] = f"{q['t0']:.3f}"; e[f'PILOT_TSPANK_{name}'] = f"{q['spk']:.3f}"
    e[f'PILOT_LIGHTC_{name}'] = f"{q['lc']:.3f},{q['kt']:.3f},{q['kb']:.3f},1.6"
    e[f'PILOT_REGDL_{name}'] = f"{q['rb']:.3f},{q['rf']:.3f},{q['rl']:.3f}"; e[f'PILOT_DITH_{name}'] = f"{q['dith']:.3f}"; e[f'PILOT_ENDK_{name}'] = f"{q['ek']:.3f}"
    if findl is not None: e[f'PILOT_FINDL_{name}'] = f'{findl:.3f}'
    return e
def job(arg):
    pre, mod, name, tag, kind = arg; out = tune.work(pre, tag); base = start_env(pre, name)
    lc = [float(x) for x in base.get(f'PILOT_LIGHTC_{name}', '0.34,0.45,1.0,1.6').split(',')]
    rd = [float(x) for x in base.get(f'PILOT_REGDL_{name}', '-0.06,0,0.06').split(',')]
    q = dict(t0=float(base.get(f'PILOT_TONE0_{name}', '0')), spk=float(base.get(f'PILOT_TSPANK_{name}', '1.0')), lc=lc[0], kt=lc[1], kb=lc[2],
             rb=rd[0], rf=rd[1], rl=rd[2], ek=0.2, dith=float(base.get(f'PILOT_DITH_{name}', '1.0')))
    inst = v4env.installed(pre, name, kind); near = RP.nearest(inst, pre, kind=kind)
    P = np.array([v['prof'] for _, v in near]); m = np.nanmean(P, 0); c0 = np.nanmean(m)
    target = c0 + (m - c0) * np.mean([np.nanstd(p) for p in P]) / max(np.nanstd(m), 1e-6)   # mean shape, refs' own contrast
    t_ac = float(np.mean([v['across'] for _, v in near])); t_en = float(np.mean([v['ends'] for _, v in near]))
    t_fin = float(np.nanmean([v['fin'] for _, v in near]))
    cache = {}; findl0 = float(base.get(f'PILOT_FINDL_{name}', '0.0')); nr = [0]
    def rend(q, findl):
        nr[0] += 1; tag_ = 'f%d' % nr[0]; e = apply(base, name, q, findl); e['PILOT_OUT'] = out
        subprocess.run([sys.executable, tune.RENDER, pre, mod, name, tag_], cwd=v4env.GEN, env=e, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return glob.glob(f'{out}/{pre}_{name}_{tag_}_{kind}_*_4f.png')[0]
    thr = [0.0]   # belly floor: not darker than the body median, or than the start render when dark marks already sit there
    def measure(f, q, findl):
        pr = RP.profile(f); L = RP.body_L(f); ac, en = RP.volume(f); fd = RP.fin_dL(f)
        c = (float(np.sqrt(np.nanmean((pr - target) ** 2))) + 1.5 * abs(ac - t_ac) + 1.5 * abs(en - t_en)
             + 2.0 * max(0.0, 0.50 - L, L - 0.64) + 1.0 * max(0.0, -0.15 - pr[0]) + 2.0 * max(0.0, thr[0] - float(np.nanmean(pr[6:9])))
             + 0.01 * q['dith'])
        return (c, f, L, pr, ac, en, fd)
    def cost(q):
        key = tuple(round(q[k], 3) for k in KN)
        if key not in cache: cache[key] = measure(rend(q, findl0), q, findl0)
        return cache[key]
    f0 = rend(q, findl0); thr[0] = min(0.0, float(np.nanmean(RP.profile(f0)[6:9])) - 0.005); os.remove(f0)
    best = cost(q); step = {k: v[0] for k, v in KN.items()}
    for _ in range(3):
        for k, (s, lo, hi) in KN.items():
            for d in (step[k], -step[k]):
                q2 = dict(q); q2[k] = float(np.clip(q[k] + d, lo, hi)); c = cost(q2)
                if c[0] < best[0] - 1e-4: q, best = q2, c
        step = {k: v * 0.6 for k, v in step.items()}
    # fins: FINDL moves the plain (non-signature) fins toward the refs' fin-over-body lightness. Front fins lie over the body, so
    # every candidate is scored with the whole cost (body + fin distance) on its own render and the best one is kept.
    findl = findl0; final_f = best[1]; fin_best = best[0] + (abs(best[6] - t_fin) if np.isfinite(t_fin) and np.isfinite(best[6]) else 0.0); fbest = best
    if np.isfinite(t_fin) and np.isfinite(best[6]):
        f2 = rend(q, findl0 + 0.10); fd2 = RP.fin_dL(f2); slope = (fd2 - best[6]) / 0.10; tried = [(findl0 + 0.10, f2)]
        if slope > 0.2:
            full = float(np.clip(findl0 + (t_fin - best[6]) / slope, -0.10, 0.30))
            for fl in (full, findl0 + 0.5 * (full - findl0)):
                if abs(fl - findl0 - 0.10) > 1e-3: tried.append((fl, rend(q, fl)))
        for fl, f in tried:
            m = measure(f, q, fl); tot = m[0] + abs(m[6] - t_fin)
            if tot < fin_best - 1e-4: fin_best, findl, final_f, fbest = tot, fl, f, m
        for fl, f in tried:
            if f != final_f and os.path.exists(f): os.remove(f)
    best = fbest
    keep = {final_f}
    for c, f, *_ in cache.values():
        if f not in keep and os.path.exists(f): os.remove(f)
    final = f'{out}/{pre}_{name}_final_{kind}_' + final_f.split(f'_{kind}_')[1]; os.replace(final_f, final)
    env = {k: v for k, v in sorted(apply(base, name, q, findl).items()) if k.startswith('PILOT_') and k != 'PILOT_OUT'}
    return name, dict(module=mod, stage=tag, env=env, fit=dict(cost=best[0], body_L=best[2], profile=list(map(float, best[3])), target=list(map(float, target)),
                                                         across=[best[4], t_ac], ends=[best[5], t_en], fin=[best[6], t_fin], findl=findl,
                                                         refs=[os.path.basename(g) for g, _ in near], knobs=q))
def main():
    a = sys.argv[1:]; pre = a[0]; j = int(a[a.index('-j') + 1]) if '-j' in a else 4; tag = a[a.index('--tag') + 1] if '--tag' in a else 'ref'
    kind = a[a.index('--kind') + 1] if '--kind' in a else 'swim'
    skip = {a[a.index(o) + 1] for o in ('-j', '--tag', '--kind') if o in a}
    names = [x for x in a[1:] if not x.startswith('-') and x not in skip]
    import importlib, swim
    swim.use_v3(pre)   # species code reads the biome's v3 colour families (pal.FAM) when it is constructed
    fishy = lambda m, n: kind == 'swim' or hasattr(getattr(importlib.import_module(m), n)(), 'lightc')   # a Fish, not a part-built crawler
    jobs = [(pre, m, n, tag, kind) for m, n in v4env.species(pre, kind) if (not names or n in names) and fishy(m, n)]
    with Pool(j) as P: R = dict(P.map(job, jobs))
    dst = os.path.join(v4env.V4, 'params', f'{pre}_{tag}.json'); old = json.load(open(dst)) if os.path.exists(dst) else {}
    old.update(R); json.dump(old, open(dst, 'w'), indent=1, sort_keys=True)
    for n, r in R.items():
        f = r['fit']; print('%-24s cost %.3f body L %.2f  across %.3f/%.3f  ends %.3f/%.3f  fin %.3f/%.3f' % (n, f['cost'], f['body_L'], *f['across'], *f['ends'], *f['fin']))
if __name__ == '__main__': main()
