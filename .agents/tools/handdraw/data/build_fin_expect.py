"""data/fin_expect_src.txt -> data/fin_expect.json (run after editing the source)"""
import json, re, glob, os
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(H, '..', '..', '..', '..'))
src = open(os.path.join(H, 'fin_expect_src.txt')).read(); exp = {}; pre = None; skip_all = {}
for line in src.splitlines():
    line = line.split('#')[0].strip()
    if not line: continue
    if line.startswith('@'): pre, line = line[1:3], line[3:].strip()
    for item in [x.strip() for x in line.split(';') if x.strip()]:
        if item.startswith('skip_all_but'): skip_all[pre] = set(item.split()[1:]); continue
        parts = item.split(); name = '%s_%s' % (pre, parts[0]); e = {}
        for t in parts[1:]:
            if t == 'skip': e['skip'] = 1
            elif t == 'd?': e['d'] = None
            elif re.match(r'd\d$', t): e['d'] = int(t[1:])
            elif t == 'ad1': e['ad'] = 1
            elif t.startswith('an='): e['an'] = t[3:]
            elif t in ('pv0', 'pv1'): e['pv'] = int(t[2])
            elif t == 'ca=f': e['ca'] = ['forked', 'emarginate']
            elif t == 'ca=r': e['ca'] = ['rounded', 'truncate', 'pointed']
        exp[name] = e
for f in glob.glob(os.path.join(ROOT, 'assets/creatures/*/*/sp_*_4f.png')):
    n = os.path.basename(f).split('_swim')[0].split('_move')[0]
    if n[3:] not in skip_all.get('sp', set()): exp.setdefault(n, {'skip': 1})
json.dump(exp, open(os.path.join(H, 'fin_expect.json'), 'w'), indent=0, sort_keys=True); print(len(exp), 'expectations')
