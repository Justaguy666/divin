"""Marsh Swamp batch 3 - bottom dwellers and crawlers (stone loach, weatherfish, bullhead, newts, axolotl, turtles, snail and crayfish).
v5 Cel-Shading Redesign: Unique silhouettes per species, zero dithering (PILOT_DITH=0.0),
soft sel-out outlines (0.28-0.38), and crawlers redrawn authentically from crawl2.py.
"""
import math, numpy as np
import pal; pal.use('ms')
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_poly, m_dash
from pal import ramp, FAM, fc
from v3h import scatter, fin_spots
from sp1 import bands, np_r

ALL = ['stone_loach', 'european_weatherfish', 'european_bullhead', 'axolotl', 'chinese_fire_bellied_newt', 'great_crested_newt',
       'chinese_softshell_turtle', 'european_pond_turtle', 'great_pond_snail', 'noble_crayfish']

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

def stone_loach():
    # 1. Stone Loach: slender round-bodied loach, brass-olive with large soft brown blotches, 6 barbels, dark vertical tail bar
    P = [
        (0.00, .44, -.44),
        (0.10, .58, -.58),
        (0.30, .86, -.88),
        (0.55, 1.0, -.98),
        (0.75, .96, -.98),
        (0.88, .80, -.84),
        (0.96, .52, -.60),
        (1.00, .20, -.36)
    ]
    back  = ['#201c10', '#36301a', '#544a28', '#786c3a', '#a69654', '#decda0']
    flank = ['#262214', '#3e361e', '#5e522e', '#847442', '#b2a05e', '#e6d8a8']
    belly = ['#2c2818', '#463e26', '#685c3a', '#908254', '#c0b27e', '#eee6be']
    F = Fish('stone_loach', 28, 6.8, P, make_bands(back, flank, belly, (0.38, 0.42), (0.86, 0.86)), tilt=0, eye=(0.86, 0.28, 1, '#a89860'))
    B = F.B
    # Large soft dark brown blotches along the side
    d_col = '#1a160c'
    for u_bl, t_bl in ((.16, .50), (.30, .60), (.44, .45), (.58, .55), (.72, .48)):
        F.marks += [m_spot(B, u_bl, t_bl, 1.2, d_col, aspect=1.3)]
    # Dark vertical bar across tail base
    F.marks += [m_bar(B, .04, .12, .88, 1.2, '#141008')]
    # 6 barbels around mouth
    bc = '#e6d8a8'
    bb1 = barbel(B, .99, .55, 2.2, 0, bc)
    bb2 = barbel(B, .98, .68, 2.0, -35, bc)
    bb3 = barbel(B, .97, .78, 1.8, -65, bc)
    # Fins
    c = caudal(B, 'truncate', 4.8, col='#b2a05e')
    d = dorsal(B, .44, .58, 3.2, 'round', col='#b2a05e', n=8)
    a = anal(B, .16, .28, 2.4, 'round', col='#b2a05e', n=6)
    pel = pelvic(B, .46, 2.4, col='#c0b27e')
    pec = pectoral(B, .84, .76, 3.4, ang=-8, col='#c0b27e')
    F.fins += [c, d, a, pel, pec, bb1, bb2, bb3]
    return _crawlfish(F)

def european_weatherfish():
    # 2. European Weatherfish: long eel-like loach, pale golden upper stripe over broad dark midline stripe, 10 barbels, round tail
    P = [
        (0.00, .48, -.48),
        (0.08, .62, -.62),
        (0.28, .88, -.88),
        (0.58, 1.0, -.98),
        (0.80, .96, -.96),
        (0.92, .80, -.80),
        (0.97, .50, -.54),
        (1.00, .18, -.28)
    ]
    back  = ['#1e160e', '#322416', '#4e3a24', '#725434', '#9e784c', '#d2aa78']
    flank = ['#241a10', '#3a2a1a', '#584028', '#7e5c3c', '#ac8256', '#deba8c']
    belly = ['#2a2014', '#423220', '#624c32', '#8c6e4a', '#ba966a', '#e8cc9e']
    F = Fish('european_weatherfish', 40, 6.6, P, make_bands(back, flank, belly, (0.38, 0.42), (0.86, 0.86)), tilt=0, eye=(0.90, 0.32, 1, '#b8a060'))
    B = F.B
    # Pale golden upper stripe and broad dark midline stripe
    gold_st = '#eed078'
    dark_st = '#140e08'
    F.marks += [m_stripe(B, .02, .94, [(.02, .26), (.94, .24)], 1.1, gold_st)]
    F.marks += [m_stripe(B, .02, .96, [(.02, .52), (.96, .50)], 1.5, dark_st)]
    # Barbels around mouth
    bc = '#eed078'
    bb1 = barbel(B, .995, .50, 2.6, 0, bc)
    bb2 = barbel(B, .990, .64, 2.4, -30, bc)
    bb3 = barbel(B, .980, .76, 2.0, -60, bc)
    bb4 = barbel(B, .985, .30, 2.0, 25, bc)
    # Fins
    fin_col = '#ac8256'
    c = caudal(B, 'round', 5.2, col=fin_col)
    d = dorsal(B, .38, .52, 2.8, 'round', col=fin_col, n=8)
    a = anal(B, .14, .26, 2.2, 'round', col=fin_col, n=6)
    pel = pelvic(B, .40, 2.0, col=fin_col)
    pec = pectoral(B, .88, .78, 2.8, ang=-8, col=fin_col)
    F.fins += [c, d, a, pel, pec, bb1, bb2, bb3, bb4]
    return _crawlfish(F)

def european_bullhead():
    # 3. European Bullhead: giant flat head, eyes on top, 3 dark saddle bands, huge barred fan pectorals, two dorsal fins
    P = [
        (0.00, .36, -.36),
        (0.10, .46, -.46),
        (0.30, .70, -.76),
        (0.50, .86, -.90),
        (0.66, .98, -.98),
        (0.80, 1.0, -.98),
        (0.90, .84, -.86),
        (0.96, .56, -.60),
        (1.00, .22, -.30)   # wide blunt flattened head
    ]
    back  = ['#1e1410', '#34221a', '#50362a', '#74503e', '#a0745c', '#d2aa92']
    flank = ['#241812', '#3c281e', '#5a3e30', '#805a46', '#ae8066', '#dec0aa']
    belly = ['#2a201a', '#44342a', '#645042', '#8c7260', '#ba9e8c', '#e6d2c4']
    F = Fish('european_bullhead', 28, 9.6, P, make_bands(back, flank, belly, (0.40, 0.44), (0.86, 0.86)), tilt=0, eye=(0.84, 0.20, 2, '#d4a850'))
    B = F.B
    # 3 bold dark saddle bands
    d_col = '#120a06'
    for u_bar in (.14, .36, .58):
        F.marks += [m_bar(B, u_bar, .12, .88, 1.6, d_col, lean=0.3)]
    # Soft mottling spots on flank
    for u_sp, t_sp in ((.24, .60), (.46, .64), (.70, .50)):
        F.marks += [m_spot(B, u_sp, t_sp, 0.9, d_col)]
    # Huge fan pectoral fin with dark bars
    x0, y0 = .78 * B.L, B.yat(.78, .56)
    pec = pectoral(B, .78, .56, 6.2, ang=-18, width=0.75, col='#ae8066', sig=True)
    def pec_band(X, Y):
        d = np.hypot(X - x0, Y - y0)
        return ((d % 2.2) < 0.9) & (d > 1.6)
    pec['band'] = [(pec_band, '#1e1410')]
    # Dorsals and caudal
    d1 = dorsal(B, .60, .74, 2.8, 'round', col='#a0745c', n=7)
    d2 = dorsal(B, .22, .58, 3.4, 'round', col='#a0745c', n=12)
    a = anal(B, .20, .50, 2.8, 'round', col='#ae8066', n=10)
    pel = pelvic(B, .70, 2.6, col='#ba9e8c')
    c = caudal(B, 'round', 5.0, col='#a0745c')
    F.fins += [c, d1, d2, a, pel, pec]
    return _crawlfish(F)

# Crawlers authentically redrawn from photos in crawl2.py
from crawl2 import (
    axolotl, chinese_fire_bellied_newt, great_crested_newt,
    chinese_softshell_turtle, european_pond_turtle,
    great_pond_snail, noble_crayfish
)

SCENE = {
    'stone_loach': dict(speed=8, fps=8, bob_amount=0.5, move_time=(1, 3), idle_time=(2, 6), crowd_radius=(40, 8)),
    'european_weatherfish': dict(speed=8, fps=8, bob_amount=0.5, move_time=(1, 4), idle_time=(2, 6), crowd_radius=(50, 8)),
    'european_bullhead': dict(speed=6, fps=7, bob_amount=0.0, move_time=(0.5, 2), idle_time=(2, 6), crowd_radius=(45, 8)),
    'axolotl': dict(speed=5, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(3, 8), crowd_radius=(60, 8)),
    'chinese_fire_bellied_newt': dict(speed=6, fps=7, bob_amount=0.5, move_time=(1, 4), idle_time=(2, 5), crowd_radius=(40, 8)),
    'great_crested_newt': dict(speed=6, fps=7, bob_amount=0.5, move_time=(1, 4), idle_time=(2, 5), crowd_radius=(50, 8)),
    'chinese_softshell_turtle': dict(band=(150, 256), speed=12, fps=7, crowd=90, rest=(1.5, 4.0)),
    'european_pond_turtle': dict(speed=6, fps=6, bob_amount=0.5, move_time=(2, 5), idle_time=(2, 5), crowd_radius=(55, 8)),
    'great_pond_snail': dict(speed=2, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(6, 10), idle_time=(2, 6), crowd_radius=(30, 8)),
    'noble_crayfish': dict(speed=10, fps=8, bob_amount=0.5, move_time=(1, 4), idle_time=(1, 3), crowd_radius=(55, 8)),
}
