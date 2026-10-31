"""Forest Stream batch 3 - bottom dwellers and crawlers.
Redesigned Nov 2026: 100% unique biological profiles (P per species), clean cel-shading (PILOT_DITH=0.0),
soft sel-out outlines (0.28-0.38), and crawlers redrawn from photos in crawl2.py.
"""
import math, numpy as np
import pal; pal.use('fs')
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_poly, m_dash
from pal import ramp, FAM, fc
from v3h import scatter, fin_spots
from fs1 import low
from sp1 import bands, np_r

ALL = ['northern_madtom', 'stonecat', 'mottled_sculpin', 'hellbender', 'mudpuppy', 'appalachian_brook_crayfish', 'rusty_crayfish', 'eastern_musk_turtle', 'silty_hornsnail']

def make_bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.84, 0.84)):
    return [(b1[0], b1[1], back), (b2[0], b2[1], flank), (1.01, 1.01, belly)]

def _crawlfish(F):
    F.crawl = True; F.tilt = 0
    for f in F.fins:
        if f['kind'] in ('pectoral', 'pelvic'):
            f['amp'] = 1.6
            f['dir'] = np.array([1.0, 0.0])
            f['floor'] = True
        if f['kind'] == 'caudal':
            f['crawl_tail'] = True
    return F

def northern_madtom():
    # 1. Northern Madtom: chunky bottom catfish, wedge head, 3 bold dark saddles, dark tail crescent, pale barbels
    P = [(0, .40, -.40), (.10, .54, -.54), (.28, .84, -.86), (.52, .98, -.96), (.72, .96, -.94), (.86, .78, -.84), (.96, .46, -.58), (1, .16, -.32)]
    back  = ['#24180e', '#3c2a18', '#5e4226', '#86603a', '#bca074', '#eeddc0']
    flank = ['#281c10', '#44301c', '#6c4e2e', '#9a7044', '#cca87c', '#f2e2cc']
    belly = ['#2a221a', '#443a2e', '#665848', '#90806c', '#c6baa8', '#ece6dc']
    F = Fish('northern_madtom', 24, 7.2, P, make_bands(back, flank, belly, (0.38, 0.42), (0.86, 0.86)), eye=(0.86, 0.30, 1, '#a88c58'))
    B = F.B
    d_col = '#1a1008'
    # 3 bold black saddles: under dorsal, over adipose, at tail base
    F.marks += [m_bar(B, u, 2.8, 0, .78, d_col, lean=0.3) for u in (.12, .34, .58)]
    # Dark mottling spots on head
    F.marks += [m_spot(B, u, t, .6, d_col) for u, t in ((.82, .30), (.89, .44), (.78, .52))]
    # Fins: continuous adipose to rounded caudal with dark crescent
    c_fin = caudal(B, 'round', 5.6, col='#9a7044')
    c_fin['band'] = [(lambda X, Y: (X < -1.6) & (X > -3.4), '#22140a')]
    df = dorsal(B, .50, .60, 3.6, 'tri', col='#9a7044', n=6)
    ad = dorsal(B, .02, .40, 1.8, 'flat', col='#9a7044', n=14, lean=0)
    af = anal(B, .10, .30, 2.6, 'round', col='#cca87c', n=9)
    pf = pelvic(B, .46, 2.6, col='#cca87c')
    pec = pectoral(B, .84, .74, 3.8, ang=-8, width=0.35, col='#cca87c')
    # 4 pale barbels
    ang = (-5, -30, -55, 20)
    barbs = [barbel(B, .99 - .02 * (i % 2), .50 + .12 * i if i < 3 else .20, 3.2 - .3 * i, ang[i], '#ece6dc') for i in range(4)]
    F.fins += [c_fin, df, ad, af, pf, pec] + barbs
    F.mouth = (.62, 1.0)
    return _crawlfish(F)

def stonecat():
    # 2. Stonecat: flat-headed slender stone catfish, pale nape saddle before dorsal, pale margin on truncate tail
    P = [(0, .38, -.38), (.10, .52, -.52), (.30, .80, -.82), (.56, .96, -.94), (.76, .98, -.94), (.88, .84, -.82), (.96, .52, -.56), (1, .18, -.28)]
    back  = ['#1e2016', '#343826', '#52583e', '#76805c', '#b0baa0', '#e2e8da']
    flank = ['#22241a', '#3a3e2e', '#5a6048', '#80886c', '#b8c2aa', '#e6ece0']
    belly = ['#242620', '#3c4038', '#5c6056', '#82887e', '#bebee6', '#eceee8']
    F = Fish('stonecat', 32, 8.6, P, make_bands(back, flank, belly, (0.38, 0.42), (0.86, 0.86)), eye=(0.87, 0.30, 1, '#a89460'))
    B = F.B
    pale = '#dce4d0'
    # Pale nape saddle in front of dorsal and small pale blotch behind dorsal
    F.marks += [(lambda x, y, uu, tt: (uu > .64) & (uu < .72) & (tt < .62), pale),
                (lambda x, y, uu, tt: (uu > .40) & (uu < .46) & (tt < .46), pale)]
    # Truncate caudal with pale white-cream margin
    c_fin = caudal(B, 'truncate', 5.6, col='#80886c')
    c_fin['band'] = [(lambda X, Y: X < -4.2, '#f0f4ea')]
    df = dorsal(B, .50, .60, 3.6, 'tri', col='#80886c', n=6)
    ad = dorsal(B, .02, .40, 1.8, 'flat', col='#80886c', n=14, lean=0)
    af = anal(B, .10, .30, 2.6, 'round', col='#b8c2aa', n=9)
    pf = pelvic(B, .46, 2.6, col='#b8c2aa')
    pec = pectoral(B, .84, .74, 3.8, ang=-8, width=0.35, col='#b8c2aa')
    ang = (-5, -30, -55, 20)
    barbs = [barbel(B, .99 - .02 * (i % 2), .50 + .12 * i if i < 3 else .20, 3.2 - .3 * i, ang[i], '#eceee8') for i in range(4)]
    F.fins += [c_fin, df, ad, af, pf, pec] + barbs
    F.mouth = (.60, 1.2)
    return _crawlfish(F)

def mottled_sculpin():
    # 3. Mottled Sculpin: huge flattened wedge head, eyes on top, barred fan pectorals, orange-edged first dorsal
    P = [(0, .34, -.34), (.10, .44, -.44), (.28, .68, -.72), (.48, .84, -.88), (.65, .98, -.98), (.80, 1.0, -.98), (.90, .84, -.84), (.96, .54, -.58), (1, .20, -.28)]
    back  = ['#1e2212', '#343c20', '#526034', '#788a4c', '#b4c48a', '#e4eed0']
    flank = ['#222416', '#3c3e28', '#5e6040', '#888c60', '#c2c498', '#eeeeda']
    belly = ['#22221c', '#383830', '#545448', '#7c7c6e', '#bcbaa8', '#ecece0']
    F = Fish('mottled_sculpin', 28, 9.4, P, make_bands(back, flank, belly, (0.40, 0.44), (0.86, 0.86)), eye=(0.84, 0.20, 2, '#d4ac50'))
    B = F.B
    d_col = '#161a0c'
    # 3 dark saddles and soft mottling
    F.marks += [m_bar(B, u, 2.6, 0, .74, d_col, lean=0.4) for u in (.14, .36, .58)]
    F.marks += [m_spot(B, u, t, .8, '#343c20') for u, t in scatter(6, .20, .82, .46, .70, seed=0.33, gap=0.11)]
    # First dorsal with vibrant orange edge and dark blotch
    d1 = dorsal(B, .60, .74, 3.0, 'round', col='#788a4c', n=7, sig=True)
    d1['band'] = [(lambda X, Y, B=B: Y > B.top(X) + 2.0, '#e26a28'),
                  (lambda X, Y, B=B: (Y > B.top(X) + 0.6) & (Y < B.top(X) + 1.8) & (X < .67 * B.L), '#161a0c')]
    # Second dorsal & caudal
    d2 = dorsal(B, .22, .58, 3.4, 'round', col='#788a4c', n=12)
    c_fin = caudal(B, 'round', 5.0, col='#788a4c')
    af = anal(B, .20, .50, 2.8, 'round', col='#c2c498', n=10)
    pf = pelvic(B, .70, 2.6, col='#bcbaa8')
    # Massive barred fan pectoral fin
    x0, y0 = .78 * B.L, B.yat(.78, .56)
    pec = pectoral(B, .78, .56, 6.2, ang=-18, width=0.75, col='#888c60', sig=True)
    pec['band'] = [(lambda X, Y: ((np.hypot(X - x0, Y - y0) % 2.2) < 0.9) & (np.hypot(X - x0, Y - y0) > 1.6), '#222416')]
    F.fins += [c_fin, d1, d2, af, pf, pec]
    F.mouth = (.56, 1.6)
    return _crawlfish(F)

# Crawlers redrawn from photos in crawl2.py
from crawl2 import hellbender, mudpuppy, appalachian_brook_crayfish, rusty_crayfish, eastern_musk_turtle, silty_hornsnail

SCENE = {
    'northern_madtom': dict(speed=8, fps=8, bob_amount=0.5, move_time=(1, 3), idle_time=(2, 5), crowd_radius=(40, 8)),
    'stonecat': dict(speed=8, fps=8, bob_amount=0.5, move_time=(1, 3), idle_time=(2, 6), crowd_radius=(50, 8)),
    'mottled_sculpin': dict(speed=6, fps=7, bob_amount=0.0, move_time=(0.5, 2), idle_time=(2, 6), crowd_radius=(45, 8)),
    'hellbender': dict(speed=5, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(3, 8), crowd_radius=(80, 8)),
    'mudpuppy': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 6), crowd_radius=(60, 8)),
    'appalachian_brook_crayfish': dict(speed=10, fps=8, bob_amount=0.5, move_time=(1, 4), idle_time=(1, 3), crowd_radius=(50, 8)),
    'rusty_crayfish': dict(speed=10, fps=8, bob_amount=0.5, move_time=(1, 4), idle_time=(1, 3), crowd_radius=(50, 8)),
    'eastern_musk_turtle': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 5), crowd_radius=(55, 8)),
    'silty_hornsnail': dict(speed=2, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(6, 10), idle_time=(2, 6), crowd_radius=(30, 8)),
}
