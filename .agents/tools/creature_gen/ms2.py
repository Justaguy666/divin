"""Marsh Swamp batch 2 - medium & predatory fish (crucian carp, rudd, tench, perch, ruffe, pumpkinseed, sleeper, mandarin, bullhead, pickerel, eels, snakehead, pike, wels).
v5 Cel-Shading Redesign: Unique silhouettes per species (no CARP/PERCH/SUNF/PIKE/EEL templates), zero dithering,
clean cel-shaded palettes with distinct markings, high contrast against dark peat swamp water."""
import numpy as np
import pal; pal.use('ms')
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from pal import ramp, FAM, fc
from v3h import m_hline, scatter, fin_spots, trail

ALL = ['crucian_carp', 'rudd', 'tench', 'european_perch', 'ruffe', 'pumpkinseed', 'amur_sleeper', 'mandarin_fish', 'black_bullhead',
       'grass_pickerel', 'asian_swamp_eel', 'european_eel', 'northern_snakehead', 'northern_pike', 'wels_catfish']

def make_bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.84, 0.84)):
    return [(b1[0], b1[1], back), (b2[0], b2[1], flank), (1.01, 1.01, belly)]

def np_r(a, b, n):
    return np.linspace(a, b, n)

def crucian_carp():
    # 1. Crucian Carp: high arched brass-bronze disc, no barbels, long convex dorsal, small caudal base spot
    P = [
        (0.00, .32, -.30),
        (0.10, .48, -.46),
        (0.26, .84, -.78),
        (0.45, 1.0, -.96),
        (0.60, 1.0, -.94),
        (0.75, .90, -.82),
        (0.86, .66, -.58),
        (0.95, .38, -.34),
        (1.00, .10, -.12)
    ]
    back  = ['#221c0e', '#3a301a', '#584a28', '#7c6838', '#ab9252', '#deca86']
    flank = ['#2c2412', '#483a1e', '#6e5a30', '#9a8044', '#c6aa60', '#ecd894']
    belly = ['#342c18', '#524628', '#7a6a42', '#a89462', '#d4c28c', '#f4e8bc']
    F = Fish('crucian_carp', 32, 17.0, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=14, eye=(0.84, 0.40, 2, '#d8bc60'))
    B = F.B
    # Dark juvenile caudal base spot
    F.marks += [m_spot(B, .08, .50, 1.0, '#1c160a')]
    # Long convex brass dorsal fin
    d = dorsal(B, .34, .64, 4.4, 'low', col='#ab9252', lean=0.4, n=16)
    a = anal(B, .18, .32, 3.2, 'tri', col='#ab9252', lean=0.4, n=10)
    c = caudal(B, 'emarg', 6.6, col='#c6aa60')
    pel = pelvic(B, .48, 2.6, col='#c6aa60')
    pec = pectoral(B, .76, .68, 3.2, col='#c6aa60')
    F.fins += [c, d, a, pel, pec]
    return F

def rudd():
    # 2. Rudd: upturned mouth, reed-green back over brilliant golden flank, blazing crimson fins, red-orange eye
    P = [
        (0.00, .28, -.26),
        (0.12, .44, -.42),
        (0.28, .78, -.72),
        (0.46, .96, -.90),
        (0.62, .98, -.88),
        (0.76, .88, -.78),
        (0.88, .62, -.52),
        (0.96, .34, -.22),
        (1.00, .14, -.04)   # upturned mouth
    ]
    back  = ['#1c2614', '#2e3e20', '#465e32', '#648448', '#8cb268', '#c0dc9e']
    flank = ['#282c16', '#464c24', '#6e763a', '#9ca652', '#cad674', '#eef6ae']
    belly = ['#30341c', '#4e542e', '#768048', '#a4b06a', '#d2dc98', '#f6fadc']
    F = Fish('rudd', 32, 13.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=15, eye=(0.84, 0.42, 2, '#e04018'))
    B = F.B
    # Blazing scarlet crimson fins
    red_fin = '#d82818'
    d = dorsal(B, .36, .54, 4.4, 'tri', col=red_fin, lean=0.6, sig=True, n=12)
    a = anal(B, .18, .34, 3.4, 'tri', col=red_fin, lean=0.5, sig=True, n=10)
    c = caudal(B, 'fork', 7.0, col=red_fin, sig=True)
    pel = pelvic(B, .46, 2.6, col=red_fin, sig=True)
    pec = pectoral(B, .76, .66, 3.0, col='#cad674')
    F.fins += [c, d, a, pel, pec]
    return F

def tench():
    # 3. Tench: thick velvety dark olive-brass cylinder, deep caudal peduncle, tiny ruby eye, tiny barbel, round paddle fins
    P = [
        (0.00, .48, -.46),
        (0.12, .60, -.58),
        (0.30, .86, -.84),
        (0.50, 1.0, -.98),
        (0.68, 1.0, -.96),
        (0.82, .88, -.84),
        (0.92, .64, -.58),
        (0.97, .38, -.34),
        (1.00, .12, -.12)
    ]
    back  = ['#182012', '#28341c', '#3c4e2a', '#566e3c', '#7c9c58', '#b0cc8e']
    flank = ['#202614', '#343e20', '#4e5c30', '#6e8246', '#98b064', '#cce09c']
    belly = ['#282c18', '#3e4426', '#5c643a', '#808a52', '#aab474', '#dce4a8']
    F = Fish('tench', 38, 14.0, P, make_bands(back, flank, belly, (0.38, 0.42), (0.86, 0.86)), tilt=11, eye=(0.86, 0.38, 2, '#d41818'))
    B = F.B
    # Thick rounded dark olive fins
    fin_col = '#566e3c'
    bb = barbel(B, .98, .60, 2.2, -40, col='#182012')
    d = dorsal(B, .38, .58, 4.4, 'round', col=fin_col, lean=0.3, n=14)
    a = anal(B, .18, .34, 3.6, 'round', col=fin_col, lean=0.3, n=10)
    c = caudal(B, 'round', 6.0, col=fin_col)
    pel = pelvic(B, .48, 3.0, col=fin_col)
    pec = pectoral(B, .78, .68, 3.6, col=fin_col)
    F.fins += [c, d, a, pel, pec, bb]
    return F

def european_perch():
    # 4. European Perch: steep humped nape, 5 bold black tiger bars, spiny dorsal with black rear spot, bright scarlet lower fins
    P = [
        (0.00, .30, -.28),
        (0.12, .44, -.40),
        (0.28, .82, -.72),
        (0.45, 1.0, -.90),
        (0.60, .98, -.86),
        (0.74, .88, -.78),
        (0.86, .66, -.56),
        (0.95, .36, -.30),
        (1.00, .08, -.10)
    ]
    back  = ['#1a2412', '#2c3c1e', '#425a2e', '#608042', '#86ae60', '#bce098']
    flank = ['#222a14', '#384420', '#546632', '#789048', '#a4c264', '#d6eca0']
    belly = ['#2c3218', '#444c26', '#646e3a', '#8a9854', '#b6c476', '#e4eec0']
    F = Fish('european_perch', 34, 13.4, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=14, eye=(0.84, 0.40, 2, '#d8a838'))
    B = F.B
    # 5 bold dark vertical bars
    bar_col = '#10160a'
    for u_bar in (.28, .40, .52, .64, .76):
        F.marks += [m_bar(B, u_bar, .12, .88, 1.5, bar_col)]
    # Spiny first dorsal with dark rear blotch, separate soft dorsal
    d1 = dorsal(B, .52, .76, 4.8, 'spiny', col='#86ae60', lean=0.4, n=12)
    d1['band'] = [(lambda X, Y, B=B: (X < .56*B.L) & (Y > B.top(X) + 2.0), '#080c05')]
    d2 = dorsal(B, .28, .48, 3.8, 'round', col='#86ae60', lean=0.3, n=10)
    # Bright scarlet lower fins
    red_fin = '#e62c16'
    a = anal(B, .18, .34, 3.4, 'tri', col=red_fin, sig=True, lean=0.4, n=10)
    c = caudal(B, 'emarg', 6.6, col=red_fin, sig=True)
    pel = pelvic(B, .50, 2.8, col=red_fin, sig=True)
    pec = pectoral(B, .76, .66, 3.2, col='#a4c264')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def ruffe():
    # 5. Ruffe: chunky big head with mucous pits, long continuous spotted dorsal, peat-mottled body, amethyst eye
    P = [
        (0.00, .30, -.28),
        (0.12, .44, -.42),
        (0.28, .78, -.72),
        (0.46, .95, -.88),
        (0.62, 1.0, -.92),
        (0.78, .92, -.86),
        (0.88, .72, -.68),
        (0.96, .44, -.40),
        (1.00, .14, -.16)
    ]
    back  = ['#201a14', '#382e24', '#564638', '#7c6652', '#a88e74', '#dec8b0']
    flank = ['#262018', '#403428', '#60503e', '#86725a', '#b29c80', '#e4d2bc']
    belly = ['#2c241c', '#463a2e', '#685846', '#8e7c66', '#baaa94', '#eae0d2']
    F = Fish('ruffe', 26, 9.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=16, eye=(0.82, 0.40, 2, '#9a6088'))
    B = F.B
    # Peat speckles on body
    d_col = '#18120c'
    F.marks += [m_spot(B, u, t, 0.8, d_col) for u, t in scatter(10, .20, .85, .20, .80, seed=0.33, gap=0.08)]
    # Long continuous dorsal fin with dark spot rows
    d = dorsal(B, .28, .72, 4.4, 'spiny', col='#a88e74', lean=0.3, n=16)
    a = anal(B, .18, .32, 2.8, 'round', col='#b29c80', lean=0.3, n=8)
    c = caudal(B, 'emarg', 5.6, col='#b29c80')
    pel = pelvic(B, .52, 2.2, col='#b29c80')
    pec = pectoral(B, .78, .68, 2.8, col='#b29c80')
    F.fins += [c, d, a, pel, pec]
    return F

def pumpkinseed():
    # 6. Pumpkinseed: deep discoid sunfish, bright orange-scarlet ear flap tip, wavy blue cheek lines, golden breast, coral flecks
    P = [
        (0.00, .32, -.30),
        (0.10, .54, -.50),
        (0.24, .88, -.84),
        (0.42, 1.0, -.98),
        (0.60, 1.0, -.98),
        (0.76, .90, -.84),
        (0.86, .70, -.60),
        (0.94, .42, -.36),
        (1.00, .06, -.12)
    ]
    back  = ['#1a2614', '#2c3e20', '#445e32', '#628448', '#88b264', '#bce09a']
    flank = ['#282c16', '#464a22', '#6e7436', '#9ea44e', '#d0d46e', '#f4f6a2']
    belly = ['#38240e', '#5e3c16', '#8e5c22', '#c68230', '#f4aa44', '#fed478']
    F = Fish('pumpkinseed', 28, 16.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.70, 0.72)), tilt=15, eye=(0.81, 0.36, 2, '#d43018'))
    B = F.B
    # Bright turquoise-blue wavy cheek vermiculations
    tq = '#4cd4ea'
    F.marks += [m_dash(B, .70, .86, .48, 1.0, tq, period=2.0, on=1.2)]
    F.marks += [m_dash(B, .72, .88, .58, 1.0, tq, period=2.0, on=1.2)]
    # Jet-black ear flap with bright scarlet red tip
    F.marks += [m_spot(B, .74, .42, 1.4, '#0c1008')]
    F.marks += [m_spot(B, .71, .42, 0.8, '#ff2010')]
    # Coral-orange flecks on flank
    F.marks += [m_spot(B, u, t, 0.7, '#f07830') for u, t in scatter(8, .30, .75, .25, .75, seed=0.58, gap=0.08)]
    # High fins
    d = dorsal(B, .28, .68, 5.0, 'spiny', col='#88b264', lean=0.3, n=16)
    a = anal(B, .18, .40, 4.0, 'tri', col='#f4aa44', lean=0.4, n=12)
    c = caudal(B, 'emarg', 6.0, col='#d0d46e')
    pel = pelvic(B, .46, 3.2, col='#f4aa44')
    pec = pectoral(B, .74, .64, 3.4, col='#d0d46e')
    F.fins += [c, d, a, pel, pec]
    return F

def amur_sleeper():
    # 7. Amur Sleeper: bulky predatory body, huge broad head with upturned mouth, fan pectoral fins, peat blotches
    P = [
        (0.00, .40, -.38),
        (0.12, .54, -.52),
        (0.30, .84, -.80),
        (0.50, .98, -.96),
        (0.68, 1.0, -.96),
        (0.82, .92, -.90),
        (0.92, .72, -.70),
        (0.98, .44, -.44),
        (1.00, .18, -.22)   # upturned wide jaw
    ]
    back  = ['#1a1610', '#30261c', '#4c3e2e', '#705c44', '#9c8464', '#d0bc9c']
    flank = ['#201a14', '#382c20', '#564634', '#7c664e', '#a89072', '#dac8ac']
    belly = ['#262018', '#403426', '#60503c', '#88745a', '#b4a082', '#e4d6be']
    F = Fish('amur_sleeper', 30, 11.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=15, eye=(0.84, 0.36, 2, '#d4a840'))
    B = F.B
    # Large soft dark peat blotches
    d_col = '#14100c'
    for u_b, t_b in ((.30, .45), (.44, .60), (.58, .40), (.70, .55)):
        F.marks += [m_spot(B, u_b, t_b, 1.8, d_col)]
    # Two rounded dorsal fins, large fan pectoral
    d1 = dorsal(B, .54, .74, 3.8, 'round', col='#9c8464', lean=0.2, n=10)
    d2 = dorsal(B, .28, .48, 3.6, 'round', col='#9c8464', lean=0.2, n=10)
    a = anal(B, .18, .36, 3.0, 'round', col='#a89072', lean=0.2, n=8)
    c = caudal(B, 'round', 6.0, col='#a89072')
    pel = pelvic(B, .54, 2.6, col='#a89072')
    pec = pectoral(B, .78, .68, 4.0, col='#a89072')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def mandarin_fish():
    # 8. Mandarin Fish (Siniperca chuatsi): humped deep ambush predator, huge undershot jaw, bold leopard blotches, oblique eye stripe
    P = [
        (0.00, .32, -.30),
        (0.10, .50, -.48),
        (0.26, .84, -.80),
        (0.44, 1.0, -.94),
        (0.60, 1.0, -.94),
        (0.76, .88, -.86),
        (0.88, .66, -.68),
        (0.96, .38, -.46),
        (1.00, .12, -.32)   # undershot predatory jaw
    ]
    back  = ['#221a0c', '#3c2e16', '#5c4824', '#846834', '#b4924c', '#e6c878']
    flank = ['#2a2010', '#48361c', '#70562e', '#9e7c42', '#d0a85e', '#f8de8c']
    belly = ['#302614', '#504022', '#7a6438', '#aa8e52', '#d8be74', '#fcf0a4']
    F = Fish('mandarin_fish', 42, 18.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=13, eye=(0.86, 0.40, 3, '#d4a034'))
    B = F.B
    # Oblique dark stripe through eye to dorsal nape
    F.marks += [m_stripe(B, .78, 1.0, [(.78, .26), (1.0, .44)], 1.5, '#161008')]
    # Bold irregular leopard blotches on flank and tail
    d_col = '#1a1208'
    for u_sp, t_sp, r_sp in ((.22, .48, 1.6), (.34, .62, 2.2), (.42, .32, 1.8), (.54, .56, 2.4), (.66, .36, 2.0), (.74, .62, 1.8)):
        F.marks += [m_spot(B, u_sp, t_sp, r_sp, d_col)]
    # Formidable dorsal spines and rounded tail
    d1 = dorsal(B, .52, .80, 5.8, 'spiny', col='#b4924c', lean=0.4, n=14)
    d2 = dorsal(B, .26, .48, 4.4, 'round', col='#d0a85e', lean=0.3, n=10)
    a = anal(B, .18, .38, 4.0, 'tri', col='#d0a85e', lean=0.4, n=10)
    c = caudal(B, 'round', 7.4, col='#d0a85e')
    pel = pelvic(B, .52, 3.4, col='#d0a85e')
    pec = pectoral(B, .78, .66, 4.0, col='#d0a85e')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def black_bullhead():
    # 9. Black Bullhead: broad flat head, stout charcoal body, 8 jet-black barbels, pale vertical bar at base of square tail, adipose fin
    P = [
        (0.00, .40, -.38),
        (0.12, .56, -.54),
        (0.30, .86, -.84),
        (0.54, 1.0, -.98),
        (0.74, .98, -.96),
        (0.88, .82, -.82),
        (0.96, .52, -.58),
        (1.00, .20, -.36)
    ]
    back  = ['#101210', '#1c201c', '#2c322c', '#424a42', '#626e62', '#94a294']
    flank = ['#161814', '#242822', '#363c34', '#4e564a', '#727e6e', '#a8b6a2']
    belly = ['#22241a', '#363a2a', '#50563e', '#727a5a', '#9fa880', '#d8e0b6']
    F = Fish('black_bullhead', 34, 11.4, P, make_bands(back, flank, belly, (0.38, 0.42), (0.78, 0.80)), tilt=11, eye=(0.88, 0.32, 2, '#9ca074'))
    B = F.B
    # Pale vertical bar across square tail base
    F.marks += [m_bar(B, .06, .10, .90, 1.2, '#9fa880')]
    # 8 jet-black barbels (2 long maxillary, 4 chin, 2 nasal)
    blk = '#0a0c0a'
    bb1 = barbel(B, .99, .50, 5.0, 0, col=blk)     # maxillary
    bb2 = barbel(B, .97, .80, 3.4, -45, col=blk)   # chin 1
    bb3 = barbel(B, .95, .90, 3.0, -75, col=blk)   # chin 2
    bb4 = barbel(B, .97, .25, 2.4, 30, col=blk)    # nasal
    # Fins: dorsal, adipose, truncate tail
    d = dorsal(B, .56, .72, 3.8, 'tri', col='#424a42', lean=0.3, n=10)
    ad = adipose(B, .26, 4.0, 2.2, col='#424a42')
    a = anal(B, .14, .38, 3.0, 'round', col='#4e564a', lean=0.3, n=12)
    c = caudal(B, 'truncate', 5.6, col='#424a42')
    pel = pelvic(B, .46, 2.6, col='#4e564a')
    pec = pectoral(B, .78, .68, 3.2, col='#424a42')
    F.fins += [c, d, ad, a, pel, pec, bb1, bb2, bb3, bb4]
    return F

def grass_pickerel():
    # 10. Grass Pickerel: duckbill snout, dark subocular vertical teardrop bar, wavy vermiculated vertical bars, rear fin placement
    P = [
        (0.00, .32, -.30),
        (0.10, .48, -.46),
        (0.24, .78, -.74),
        (0.44, .95, -.90),
        (0.62, .98, -.92),
        (0.78, .88, -.82),
        (0.90, .68, -.58),
        (0.97, .36, -.28),
        (1.00, .12, -.12)   # duckbill snout
    ]
    back  = ['#1c2212', '#2e381e', '#44522c', '#607440', '#849e58', '#b8d48a']
    flank = ['#242a16', '#3a4424', '#546234', '#748648', '#9eb464', '#d2e896']
    belly = ['#2c321c', '#444c2c', '#626e40', '#869458', '#b0c078', '#e4f2b0']
    F = Fish('grass_pickerel', 40, 8.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=10, eye=(0.86, 0.36, 2, '#d8bc54'))
    B = F.B
    # Distinct vertical subocular teardrop bar
    F.marks += [m_stripe(B, .84, .88, [(.86, .38), (.86, .85)], 1.3, '#10160a')]
    # Wavy vermiculated vertical bars along flank
    bar_col = '#141c0e'
    for u_bar in np.linspace(.20, .80, 8):
        F.marks += [m_bar(B, u_bar, .15, .85, 1.2, bar_col)]
    # Dorsal and anal set far back
    d = dorsal(B, .16, .34, 3.8, 'round', col='#849e58', lean=0.4, n=10)
    a = anal(B, .14, .32, 3.4, 'round', col='#9eb464', lean=0.4, n=10)
    c = caudal(B, 'fork', 6.6, col='#9eb464')
    pel = pelvic(B, .46, 2.0, col='#9eb464')
    pec = pectoral(B, .82, .64, 2.4, col='#9eb464')
    F.fins += [c, d, a, pel, pec]
    return F

def asian_swamp_eel():
    # 11. Asian Swamp Eel: cylindrical snake body, NO paired fins, low continuous fin fold at tail tip, golden-earth mottling
    P = [
        (0.00, .08, -.08),
        (0.06, .24, -.24),
        (0.18, .60, -.60),
        (0.36, .88, -.88),
        (0.55, 1.0, -.98),
        (0.75, 1.0, -.98),
        (0.88, .86, -.84),
        (0.96, .54, -.50),
        (1.00, .22, -.20)
    ]
    back  = ['#22180e', '#3a2a1a', '#584028', '#7c5c3a', '#ab8254', '#ddb280']
    flank = ['#281e12', '#44321e', '#664c30', '#8e6c46', '#be9464', '#eec494']
    belly = ['#302416', '#4e3c24', '#745a38', '#9e7e50', '#cda672', '#fadb9e']
    F = Fish('asian_swamp_eel', 52, 6.4, P, make_bands(back, flank, belly, (0.38, 0.42), (0.76, 0.78)), tilt=7, eye=(0.92, 0.34, 1, '#b89c64'))
    B = F.B
    # Fine dark peat speckles along dorsal surface
    d_col = '#161008'
    F.marks += [m_spot(B, u, t, 0.6, d_col) for u, t in scatter(12, .25, .90, .20, .70, seed=0.41, gap=0.07)]
    # Strictly NO pectoral or pelvic fins!
    # Low fin fold wrapping the pointed tail
    df = dorsal(B, .0, .22, 1.6, 'low', col='#ab8254', lean=0.0, n=12)
    af = anal(B, .0, .18, 1.4, 'low', col='#be9464', lean=0.0, n=10)
    cf = caudal(B, 'lance', 3.0, spread=2.4, col='#ab8254')
    F.fins += [cf, df, af]
    return F

def european_eel():
    # 12. European Eel (Yellow Eel phase): long snake body, small fan pectorals, continuous dorsal-caudal-anal fringe, rich yellow flank
    P = [
        (0.00, .12, -.12),
        (0.08, .36, -.36),
        (0.22, .72, -.70),
        (0.40, .92, -.90),
        (0.60, 1.0, -.96),
        (0.78, .98, -.96),
        (0.90, .82, -.80),
        (0.97, .50, -.46),
        (1.00, .18, -.16)
    ]
    back  = ['#182414', '#283820', '#3c5230', '#567244', '#7a9e62', '#aecaa0']
    flank = ['#262612', '#40401e', '#62622e', '#8c8c42', '#bcbc5c', '#ecec84']
    belly = ['#2c2c16', '#484824', '#6e6e36', '#9a9a4e', '#cccc70', '#f4f49e']
    F = Fish('european_eel', 58, 6.8, P, make_bands(back, flank, belly, (0.42, 0.46), (0.72, 0.74)), tilt=7, eye=(0.92, 0.36, 1, '#b8b070'))
    B = F.B
    # Continuous dorsal fin starting at mid-body (u=0.45) wrapping to tail and anal fin
    df = dorsal(B, .0, .45, 2.0, 'low', col='#7a9e62', lean=0.1, n=24)
    af = anal(B, .0, .40, 1.8, 'low', col='#bcbc5c', lean=0.1, n=20)
    cf = caudal(B, 'round', 3.2, spread=3.2, col='#bcbc5c')
    pec = pectoral(B, .84, .64, 2.2, col='#bcbc5c')
    F.fins += [cf, df, af, pec]
    return F

def northern_snakehead():
    # 13. Northern Snakehead: flattened snake-like head, two rows of large dark python blotches, long low dorsal/anal, wide round tail
    P = [
        (0.00, .36, -.34),
        (0.10, .54, -.50),
        (0.28, .84, -.80),
        (0.48, .98, -.94),
        (0.68, 1.0, -.96),
        (0.84, .90, -.86),
        (0.94, .64, -.58),
        (1.00, .26, -.28)   # flattened snake head
    ]
    back  = ['#1c1610', '#32261c', '#4e3c2c', '#725842', '#9e7c5e', '#d2b296']
    flank = ['#221a12', '#3a2c1e', '#584432', '#7e644c', '#ac8c6c', '#dec0a4']
    belly = ['#282018', '#423426', '#64503e', '#8c725c', '#ba9e82', '#e8d2be']
    F = Fish('northern_snakehead', 52, 10.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=9, eye=(0.90, 0.36, 2, '#d4a850'))
    B = F.B
    # Dark eye streak behind eye across opercle
    F.marks += [m_stripe(B, .78, .92, [(.78, .40), (.92, .38)], 1.3, '#120e0a')]
    # Two rows of large dark python blotches along body
    d_col = '#140e0a'
    for u_b in (.16, .28, .40, .52, .64, .76):
        F.marks += [m_spot(B, u_b, .36, 2.0, d_col)]  # upper row
        F.marks += [m_spot(B, u_b + .06, .66, 1.8, d_col)]  # lower row
    # Very long dorsal (starts u=0.22 to 0.74) and anal (starts u=0.18 to 0.54)
    d = dorsal(B, .22, .74, 3.4, 'low', col='#9e7c5e', lean=0.2, n=24)
    a = anal(B, .18, .54, 3.0, 'low', col='#ac8c6c', lean=0.2, n=18)
    c = caudal(B, 'round', 6.8, col='#ac8c6c')
    pec = pectoral(B, .82, .66, 3.2, col='#ac8c6c')
    F.fins += [c, d, a, pec]
    return F

def northern_pike():
    # 14. Northern Pike: large duckbill predator, green flank covered in horizontal bean-shaped pale spots, symmetric rear fin placement
    P = [
        (0.00, .32, -.30),
        (0.08, .48, -.46),
        (0.22, .78, -.74),
        (0.42, .96, -.92),
        (0.60, 1.0, -.94),
        (0.78, .92, -.88),
        (0.90, .72, -.64),
        (0.97, .38, -.32),
        (1.00, .12, -.12)   # large duckbill snout
    ]
    back  = ['#162212', '#24361c', '#38502a', '#50703c', '#729c56', '#a4d084']
    flank = ['#1e2a16', '#304222', '#486234', '#66884a', '#8eb668', '#bee698']
    belly = ['#26321c', '#3c4c2c', '#566a40', '#768e5a', '#9cb67c', '#cce4ae']
    F = Fish('northern_pike', 64, 11.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=8, eye=(0.86, 0.36, 3, '#d8bc58'))
    B = F.B
    # Rows of pale bean-shaped spots along the green flank
    pale_spot = '#eef6c8'
    for u_s in np.linspace(.20, .80, 10):
        F.marks += [m_spot(B, u_s, .42, 0.9, pale_spot)]
        F.marks += [m_spot(B, u_s + .03, .62, 0.9, pale_spot)]
    # Blotched rear fins
    d = dorsal(B, .14, .30, 4.8, 'round', col='#729c56', lean=0.4, n=12)
    a = anal(B, .12, .28, 4.4, 'round', col='#8eb668', lean=0.4, n=12)
    c = caudal(B, 'fork', 8.2, col='#8eb668')
    pel = pelvic(B, .44, 2.6, col='#8eb668')
    pec = pectoral(B, .82, .64, 3.2, col='#8eb668')
    F.fins += [c, d, a, pel, pec]
    return F

def wels_catfish():
    # 15. Wels Catfish: huge flat head, slate-black marbled body, 2 very long maxillary barbels, tiny dorsal, very long anal fin
    P = [
        (0.00, .26, -.24),
        (0.08, .44, -.40),
        (0.22, .76, -.72),
        (0.42, .94, -.90),
        (0.60, 1.0, -.96),
        (0.78, 1.0, -.96),
        (0.90, .84, -.84),
        (0.96, .54, -.58),
        (1.00, .22, -.34)   # massive wide mouth
    ]
    back  = ['#14181a', '#22282c', '#343e44', '#4c5a62', '#6e808a', '#9cb0ba']
    flank = ['#1a2024', '#2a343a', '#3e4c54', '#586a74', '#7c929e', '#adc2ce']
    belly = ['#242c30', '#38444a', '#506068', '#6e828c', '#96acb8', '#d0e0ea']
    F = Fish('wels_catfish', 70, 13.6, P, make_bands(back, flank, belly, (0.40, 0.44), (0.80, 0.82)), tilt=8, eye=(0.92, 0.32, 2, '#b0a474'))
    B = F.B
    # Soft marbling pattern on body
    d_col = '#101416'
    for u_m, t_m in ((.20, .45), (.32, .60), (.44, .40), (.56, .65), (.68, .42)):
        F.marks += [m_spot(B, u_m, t_m, 2.4, d_col)]
    # 2 VERY LONG maxillary barbels sweeping past pectoral fin + 4 chin barbels
    blk = '#14181a'
    bb1 = barbel(B, .98, .38, 16.0, 4, col=blk, thick=0.6)  # long upper barbel
    bb2 = barbel(B, .96, .90, 3.0, -70, col=blk)            # chin barbel 1
    bb3 = barbel(B, .93, .94, 2.6, -80, col=blk)            # chin barbel 2
    # Tiny dorsal fin, VERY long anal fin extending near small caudal
    d = dorsal(B, .62, .70, 2.8, 'tri', col='#4c5a62', lean=0.2, n=6)
    a = anal(B, .04, .56, 3.2, 'low', col='#586a74', lean=0.1, n=30)
    c = caudal(B, 'round', 5.0, col='#586a74')
    pel = pelvic(B, .58, 2.8, col='#586a74')
    pec = pectoral(B, .82, .68, 4.0, col='#4c5a62')
    F.fins += [c, d, a, pel, pec, bb1, bb2, bb3]
    return F

SCENE = {
    'crucian_carp': dict(band=(120, 250), speed=14, fps=8, crowd=70, rest=(1.0, 3.0)),
    'rudd': dict(band=(20, 180), speed=22, fps=9, crowd=65),
    'tench': dict(band=(170, 256), speed=12, fps=7, crowd=85, rest=(1.5, 4.0)),
    'european_perch': dict(band=(60, 220), speed=20, fps=8, crowd=70),
    'ruffe': dict(band=(190, 256), speed=14, fps=9, crowd=50, rest=(1.0, 3.0)),
    'pumpkinseed': dict(band=(70, 220), speed=16, fps=8, crowd=60),
    'amur_sleeper': dict(band=(170, 256), speed=12, fps=8, crowd=55, rest=(2.0, 5.0)),
    'mandarin_fish': dict(band=(140, 250), speed=14, fps=7, crowd=95, rest=(2.0, 5.0)),
    'black_bullhead': dict(band=(196, 258), speed=14, fps=8, crowd=70, rest=(1.0, 3.0)),
    'grass_pickerel': dict(band=(20, 180), speed=14, fps=8, crowd=80, rest=(2.0, 5.0)),
    'asian_swamp_eel': dict(band=(210, 258), speed=10, fps=7, crowd=70, rest=(1.5, 4.0)),
    'european_eel': dict(band=(190, 258), speed=12, fps=7, crowd=90, rest=(1.0, 3.0)),
    'northern_snakehead': dict(band=(40, 220), speed=14, fps=7, crowd=100, rest=(2.0, 5.0)),
    'northern_pike': dict(band=(20, 200), speed=16, fps=7, crowd=130, rest=(2.0, 5.0)),
    'wels_catfish': dict(band=(200, 256), speed=12, fps=6, crowd=150, rest=(1.5, 4.0)),
}
