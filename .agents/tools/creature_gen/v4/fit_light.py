"""Reference method (Oct 2026): fit each swimmer's light to its own shape-matched reference fish.

  python3 v4/fit_light.py <pre> [names...] [-j N]

Starts from the species' settings in params/<pre>.json (or the v4 defaults), switches on the reference method (PILOT_FIT=ref: no
water-bracketing gap or hue steer; PILOT_DARKMAP=1: near-black marks become a dark shade of their hue) and searches tone offset,
light centre / fall-off up / fall-off down, the back and belly region offsets (PILOT_REGDL: each region keeps its own local value)
and the tone mixing, so that the body's top->bottom value profile (lib/refprofile.py) matches the mean profile of its 3
nearest-shape ac / bw / pf fish, the body median L stays inside the references' 0.50-0.64 and the back row is not darker than
-0.15. Writes the renders to <WORK>/v4_<pre>/ref/ and the settings to params/<pre>_ref.json (copy over params/<pre>.json after
Khoi's ok, then build_v4.py)."""
import os, sys, json, glob, subprocess
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v4env, tune
import numpy as np
import refprofile as RP
KN = dict(t0=(0.3, -2.5, 2.5), lc=(0.05, 0.24, 0.55), kt=(0.15, 0.1, 1.2), kb=(0.25, 0.4, 2.0), rb=(0.04, -0.14, 0.0), rf=(0.04, -0.06, 0.06), rl=(0.04, 0.0, 0.14), dith=(0.3, 0.0, 1.6))
def start_env(pre, name):
    P = os.path.join(v4env.V4, 'params', pre + '.json')
    if os.path.exists(P) and name in json.load(open(P)):
        e = dict(os.environ); e.update(json.load(open(P))[name]['env']); return e
    return tune.env_for(pre, name, dict(tune.START, **tune.FSTART), '-', fins=True)
def apply(e, name, q):
    e = dict(e); e.update(PILOT_FIT='ref', PILOT_DARKMAP='1', PILOT_STEER='0')
    e[f'PILOT_TONE0_{name}'] = f"{q['t0']:.3f}"; e[f'PILOT_LIGHTC_{name}'] = f"{q['lc']:.3f},{q['kt']:.3f},{q['kb']:.3f},1.6"
    e[f'PILOT_REGDL_{name}'] = f"{q['rb']:.3f},{q['rf']:.3f},{q['rl']:.3f}"; e[f'PILOT_DITH_{name}'] = f"{q['dith']:.3f}"
    return e
def job(arg):
    pre, mod, name = arg; out = tune.work(pre, 'ref'); base = start_env(pre, name)
    lc = [float(x) for x in base.get(f'PILOT_LIGHTC_{name}', '0.34,0.45,1.0,1.6').split(',')]
    q = dict(t0=float(base.get(f'PILOT_TONE0_{name}', '0')), lc=lc[0], kt=lc[1], kb=lc[2], rb=-0.06, rf=0.0, rl=0.06, dith=float(base.get(f'PILOT_DITH_{name}', '1.0')))
    inst = v4env.installed(pre, name); refs, target = RP.matched(inst, pre)
    cache = {}
    def cost(q):
        key = tuple(round(q[k], 3) for k in KN)
        if key not in cache:
            tag = 'f%d' % len(cache); e = apply(base, name, q); e['PILOT_OUT'] = out
            subprocess.run([sys.executable, tune.RENDER, pre, mod, name, tag], cwd=v4env.GEN, env=e, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
            f = glob.glob(f'{out}/{pre}_{name}_{tag}_swim_*_4f.png')[0]; pr = RP.profile(f); L = RP.body_L(f)
            c = float(np.sqrt(np.nanmean((pr - target) ** 2))) + 2.0 * max(0.0, 0.50 - L, L - 0.64) + 1.0 * max(0.0, -0.15 - pr[0]) + 0.01 * q['dith']
            cache[key] = (c, f, L, pr)
        return cache[key]
    best = cost(q); step = {k: v[0] for k, v in KN.items()}
    for _ in range(3):
        for k, (s, lo, hi) in KN.items():
            for d in (step[k], -step[k]):
                q2 = dict(q); q2[k] = float(np.clip(q[k] + d, lo, hi)); c = cost(q2)
                if c[0] < best[0] - 1e-4: q, best = q2, c
        step = {k: v * 0.6 for k, v in step.items()}
    for c, f, L, pr in cache.values():
        if f != best[1]: os.remove(f)
    final = f'{out}/{pre}_{name}_final_swim_' + best[1].split('_swim_')[1]; os.replace(best[1], final)
    env = {k: v for k, v in sorted(apply(base, name, q).items()) if k.startswith('PILOT_') and k != 'PILOT_OUT'}
    return name, dict(module=mod, stage='ref', env=env, fit=dict(cost=best[0], body_L=best[2], profile=list(map(float, best[3])), target=list(map(float, target)),
                                                          refs=[os.path.basename(r) for r in refs], knobs=q))
def main():
    a = sys.argv[1:]; pre = a[0]; j = int(a[a.index('-j') + 1]) if '-j' in a else 4
    names = [x for x in a[1:] if not x.startswith('-') and not x.isdigit()]
    jobs = [(pre, m, n) for m, n in v4env.species(pre) if not names or n in names]
    with Pool(j) as P: R = dict(P.map(job, jobs))
    dst = os.path.join(v4env.V4, 'params', pre + '_ref.json'); old = json.load(open(dst)) if os.path.exists(dst) else {}
    old.update(R); json.dump(old, open(dst, 'w'), indent=1, sort_keys=True)
    for n, r in R.items(): print('%-24s cost %.3f body L %.2f' % (n, r['fit']['cost'], r['fit']['body_L']))
if __name__ == '__main__': main()
