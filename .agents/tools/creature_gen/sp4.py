"""Clear Spring batch 4 - bottom dwellers and crawlers, each defined from its species name.
Redesigned with unique silhouettes, dedicated palettes and clean cel-shading.
"""
import math, numpy as np
import swim
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_dash
from pal import ramp, FAM, fc
from v3h import m_hline, scatter, fin_spots
from sp1 import bands, np_r
from parts import Crawler, part, line, ell, cap

ALL = ['cambeva', 'cascarudo', 'cascudo', 'fat_sleeper', 'southern_flounder', 'florida_cave_crayfish', 'pantanal_crab',
       'loggerhead_musk_turtle', 'toad_headed_turtle', 'rasp_elimia']

def _crawlfish(F):
    F.crawl = True; F.tilt = 0
    for f in F.fins:
        if f['kind'] in ('pectoral', 'pelvic'): f['amp'] = 1.6; f['dir'] = np.array([1.0, 0.0]); f['floor'] = True
        if f['kind'] == 'caudal': f['crawl_tail'] = True
    return F

def cambeva():
    # 1. Cambeva: slender pencil catfish, flat head, 3 pairs of barbels, pebble blotches, rear dorsal
    P = [(0, .42, -.42), (.10, .60, -.60), (.30, .90, -.90), (.60, 1.0, -1.0), (.80, .94, -.98), (.92, .70, -.86), (.98, .38, -.60), (1, .14, -.36)]
    back  = ['#3a2816', '#5c4024', '#86603a', '#b48858', '#dcbc8e', '#f6ebd8']
    flank = ['#44301c', '#6a4c2c', '#967046', '#c49c68', '#e6cca4', '#f8f2e2']
    belly = ['#4c3a26', '#745c40', '#a28460', '#d0b48c', '#eedcbe', '#faf6ec']
    F = Fish('cambeva', 30, 6.6, P, [(0.40, 0.44, back), (0.86, 0.86, flank), (1.01, 1.01, belly)], eye=(0.86, 0.24, 1, '#a0885c'))
    B = F.B
    F.marks += [m_spot(B, u, t, 1.1, '#241408', aspect=1.3) for u, t in scatter(8, .08, .80, .18, .56, seed=0.21, gap=0.08)]
    F.fins += [caudal(B, 'round', 4.6, col='#c49c68'),
               dorsal(B, .16, .28, 3.0, 'round', col='#c49c68', n=7),
               anal(B, .12, .24, 2.6, 'round', col='#e6cca4', n=7),
               pelvic(B, .44, 2.4, col='#e6cca4'),
               pectoral(B, .84, .78, 3.4, ang=-10, col='#eedcbe'),
               barbel(B, .97, .20, 2.6, 40, '#eedcbe'),
               barbel(B, .995, .60, 3.4, -10, '#eedcbe'),
               barbel(B, .97, .78, 2.8, -40, '#eedcbe')]
    return _crawlfish(F)

def cascarudo():
    # 2. Cascarudo: charcoal armored catfish, 2 rows of slanted bony plates meeting at radiant emerald seam, long barbels
    P = [(0, .44, -.44), (.10, .60, -.60), (.30, .90, -.90), (.55, 1.0, -1.0), (.75, .96, -.98), (.88, .80, -.86), (.96, .50, -.60), (1, .22, -.40)]
    back  = ['#20262a', '#343e44', '#505e68', '#748692', '#a8bac4', '#dce6ec']
    flank = ['#262e34', '#3c4850', '#5a6a76', '#8094a2', '#b4c6d2', '#e4eef4']
    belly = ['#303a42', '#485662', '#6c7c8a', '#94a6b4', '#c8d6e0', '#ecf2f6']
    F = Fish('cascarudo', 30, 8.6, P, [(0.40, 0.44, back), (0.86, 0.86, flank), (1.01, 1.01, belly)], eye=(0.87, 0.34, 1, '#d0b870'))
    B = F.B
    F.marks += [m_bar(B, u, 1.3, .06, .46, '#12161a', lean=-0.6) for u in np_r(.10, .76, 6)]
    F.marks += [m_bar(B, u + .06, 1.3, .54, .94, '#12161a', lean=0.6) for u in np_r(.10, .70, 6)]
    F.marks += [m_stripe(B, .04, .80, .50, 1.2, '#6ee2cc')]
    F.fins += [caudal(B, 'round', 5.6, col='#748692'),
               dorsal(B, .50, .62, 3.8, 'tri', col='#748692', n=6),
               adipose(B, .16, 2.0, 1.6, col='#505e68'),
               anal(B, .14, .24, 2.6, 'round', col='#b4c6d2', n=6),
               pelvic(B, .46, 2.6, col='#b4c6d2'),
               pectoral(B, .84, .72, 3.8, ang=-8, width=0.32, col='#b4c6d2'),
               barbel(B, .995, .58, 5.4, -5, '#dce6ec'),
               barbel(B, .985, .72, 4.8, -30, '#dce6ec')]
    return _crawlfish(F)

def cascudo():
    # 3. Cascudo: pleco with arched back, flat belly, tall spotted sail dorsal, asymmetrical tail, sucker mouth
    P = [(0, .36, -.30), (.10, .50, -.36), (.30, .86, -.44), (.50, 1.0, -.48), (.70, .94, -.50), (.84, .74, -.50), (.94, .46, -.44), (1, .14, -.30)]
    back  = ['#362414', '#583c22', '#825a36', '#b08252', '#dcb082', '#f6e2ce']
    flank = ['#3e2c18', '#624628', '#8e683e', '#c09460', '#e4be8e', '#f8ebdc']
    belly = ['#463420', '#6e5234', '#9c7a50', '#cea674', '#eed0a4', '#faf2e6']
    F = Fish('cascudo', 36, 13.0, P, [(0.40, 0.44, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], eye=(0.84, 0.20, 2, '#d4b46c'))
    B = F.B
    F.marks += [m_spot(B, u, t, 0.95, '#22140a') for u, t in scatter(16, .06, .90, .10, .74, seed=0.37, gap=0.07)]
    sail = dorsal(B, .46, .76, 8.0, 'tri', col='#c09460', lean=0.6, n=12)
    sail['band'] = [fin_spots([(B.L * .62 - 1.0, B.top(B.L * .62) + 2.6),
                               (B.L * .56 - 2.4, B.top(B.L * .56) + 4.6),
                               (B.L * .68 - 2.6, B.top(B.L * .68) + 5.2),
                               (B.L * .50, B.top(B.L * .50) + 1.6)], 0.85, '#22140a')]
    tail = caudal(B, 'fork', 7.2, col='#c09460', upper=0.85, lower=1.3)
    tail['band'] = [fin_spots([(-2.6, 1.6), (-4.4, -2.4), (-5.6, 0.8), (-3.2, -4.6)], 0.85, '#22140a')]
    F.fins += [tail, sail, adipose(B, .18, 2.4, 1.8, col='#825a36'),
               anal(B, .16, .26, 2.4, 'round', col='#e4be8e', n=6),
               pelvic(B, .50, 3.4, ang=-20, col='#e4be8e'),
               pectoral(B, .82, .82, 5.6, ang=-6, width=0.36, col='#c09460')]
    return _crawlfish(F)

def fat_sleeper():
    # 4. Fat Sleeper: chunky resting bottom goby, glowing cyan shoulder spot, twin rounded dorsals, pale pepper specks
    P = [(0, .44, -.44), (.10, .58, -.56), (.30, .90, -.88), (.50, 1.0, -1.0), (.70, .98, -.96), (.84, .86, -.80), (.94, .60, -.50), (1, .28, -.16)]
    back  = ['#2c241c', '#463a30', '#66584a', '#8e7e6e', '#beb0a0', '#ece4dc']
    flank = ['#342c22', '#524638', '#766856', '#a2927e', '#d0c2b0', '#f2eae2']
    belly = ['#3e342a', '#605244', '#887868', '#b6a696', '#ded4c8', '#f6f2ec']
    F = Fish('fat_sleeper', 30, 11.6, P, [(0.40, 0.44, back), (0.86, 0.86, flank), (1.01, 1.01, belly)], eye=(0.84, 0.32, 2, '#d4a85c'))
    B = F.B
    F.marks += [m_spot(B, .74, .42, 1.6, '#28b8f0')]
    F.marks += [m_spot(B, u, t, 0.85, '#f2eae2') for u, t in scatter(8, .12, .66, .28, .70, seed=0.53, gap=0.08)]
    F.marks += [m_bar(B, u, 2.0, .06, .90, '#1c1610') for u in (.26, .50)]
    F.fins += [caudal(B, 'round', 7.0, col='#8e7e6e'),
               dorsal(B, .54, .66, 4.6, 'round', col='#8e7e6e', n=7),
               dorsal(B, .24, .44, 4.8, 'round', col='#8e7e6e', n=9),
               anal(B, .20, .40, 4.2, 'round', col='#a2927e', n=9),
               pelvic(B, .66, 3.4, col='#d0c2b0'),
               pectoral(B, .76, .56, 5.0, width=0.55, col='#a2927e')]
    return _crawlfish(F)

def southern_flounder():
    # 5. Southern Flounder: flat oval camouflage flatfish, 2 white-ringed dark ocelli, twin eyes on top, undulating ribbon margins
    P = [(0, .24, -.24), (.08, .50, -.50), (.25, .86, -.86), (.50, 1.0, -1.0), (.72, .92, -.92), (.86, .70, -.66), (.95, .42, -.32), (1, .12, -.02)]
    back  = ['#382816', '#5c4226', '#86643e', '#b48c5c', '#dec092', '#f6ecdc']
    flank = ['#42301c', '#6a4e30', '#987448', '#c6a06c', '#e8cca4', '#f8f0e4']
    belly = ['#4a3824', '#74583a', '#a48256', '#d2b080', '#f0dcb8', '#faf4ec']
    F = Fish('southern_flounder', 32, 14.0, P, [(0.34, 0.36, back), (0.76, 0.76, flank), (1.01, 1.01, belly)], eye=(0.86, 0.22, 2, '#d4bc7c'))
    B = F.B
    for u, t in ((.40, .48), (.22, .68)):
        F.marks += [m_spot(B, u, t, 1.8, '#f6ecdc'), m_spot(B, u, t, 1.2, '#1a1008')]
    F.marks += [m_spot(B, u, t, 1.6, '#2a1a0c') for u, t in ((.20, .36), (.36, .62), (.52, .30), (.66, .62))]
    F.marks += [m_spot(B, .90, .12, 0.8, '#1a1008'), m_spot(B, .92, .10, 0.5, '#f8fafc')]
    df = dorsal(B, .04, .90, 3.0, 'flat', col='#b48c5c', lean=0.0, n=30, amp=0.9); df['wave'] = 3.0
    af = anal(B, .04, .74, 3.0, 'flat', col='#b48c5c', lean=0.0, n=26, amp=0.9); af['wave'] = 2.5
    F.fins += [caudal(B, 'round', 5.0, col='#b48c5c'), df, af,
               pectoral(B, .78, .40, 3.0, col='#c6a06c')]
    return _crawlfish(F)

def _turtle(name, CW, CH, shell_pts, shell_col, plas_col, skin_col, head, neck, legs, tail, seams, shell_marks, head_marks, eye, extra=None, dy=2.6, neck_r=1.7, neck_marks=()):
    R = lambda c: list(c) if isinstance(c, (list, tuple)) else ramp(c)
    sh = R(shell_col); pl = R(plas_col); sk = R(skin_col)
    S = lambda pts: [(x, y + dy) for x, y in pts]
    shell_pts = S(shell_pts); neck = S(neck); tail = S(tail); head = (head[0], head[1] + dy) + tuple(head[2:])
    legs = [((h[0], h[1] + dy), (k[0], k[1] + dy * 0.6), ft, nr) for h, k, ft, nr in legs]
    sh_m = lambda ms: [(lambda X, Y, f=f: f(X, Y - dy), c) for f, c in ms]
    seams = sh_m(seams); shell_marks = sh_m(shell_marks); head_marks = sh_m(head_marks); neck_marks = sh_m(neck_marks)
    def frame(f, idle):
        P = [part(shell_pts, sh, z=3, name='shell', marks=seams + shell_marks, lightc=(0.25, 0.3, 1.4, 1.2))]
        P.append(part(plas_col_shape, pl, z=3.2, name='plas'))
        ph = [0, 1, 0, -1][f] if not idle else 0
        hx = head[0] + (0.0 if not idle else 0.4 * [0, 1, 0, 1][f])
        P.append(part(cap(neck, neck_r), sk, z=2.4, name='neck', marks=neck_marks))
        P.append(part(ell(hx, head[1], head[2], head[3], head[4] if len(head) > 4 else 0), sk, z=2.6, name='head', marks=head_marks))
        for k, (hip, knee, foot, near) in enumerate(legs):
            lift = 1.0 if (ph != 0 and (k % 2 == 0) == (ph > 0)) else 0.0; fwd = 0.8 * ph * (1 if k % 2 == 0 else -1)
            pts = [hip, (knee[0] + fwd * 0.5, knee[1] - lift * 0.6), (foot[0] + fwd, foot[1] - lift)]
            P.append(part(cap(pts, [1.5, 1.3, 1.2]), sk, z=4 if near else 1, tone=3 if near else 2, name='leg%d' % k))
        P.append(part(cap(tail, [0.9, 0.4]), sk, z=2, name='tail'))
        if extra: P += extra(f, idle)
        return P, [(hx + eye[0], head[1] + eye[1], '#0c0e0c'), (hx + eye[0], head[1] + eye[1] - 1, '#fff0c4')]
    plas_col_shape = None
    def mk(pshape):
        nonlocal plas_col_shape; plas_col_shape = S(pshape); return Crawler(name, frame, CW, CH)
    return mk

# ------------------------------------------------------------------ part-based crawlers (reference crawlers from crawl2.py)
from crawl2 import pantanal_crab, florida_cave_crayfish, loggerhead_musk_turtle, toad_headed_turtle, rasp_elimia

SCENE = {
    'cambeva': dict(speed=10, fps=8, bob_amount=0.5, move_time=(2, 5), idle_time=(1, 3), crowd_radius=(40, 8)),
    'cascarudo': dict(speed=8, fps=8, bob_amount=0.5, move_time=(2, 5), idle_time=(1, 4), crowd_radius=(45, 8)),
    'cascudo': dict(speed=6, fps=6, bob_amount=0.0, move_time=(2, 5), idle_time=(3, 8), crowd_radius=(55, 8)),
    'fat_sleeper': dict(speed=8, fps=7, bob_amount=0.5, move_time=(1, 3), idle_time=(3, 8), crowd_radius=(50, 8)),
    'southern_flounder': dict(speed=6, fps=6, bob_amount=0.0, move_time=(1, 3), idle_time=(4, 10), crowd_radius=(60, 8)),
    'florida_cave_crayfish': dict(speed=10, fps=8, bob_amount=0.5, move_time=(1, 4), idle_time=(1, 3), crowd_radius=(50, 8)),
    'pantanal_crab': dict(speed=10, fps=9, bob_amount=0.5, move_time=(1, 3), idle_time=(1, 4), crowd_radius=(45, 8)),
    'loggerhead_musk_turtle': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 5), crowd_radius=(55, 8)),
    'toad_headed_turtle': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 5), crowd_radius=(60, 8)),
    'rasp_elimia': dict(speed=2, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(6, 10), idle_time=(2, 6), crowd_radius=(30, 8)),
}
