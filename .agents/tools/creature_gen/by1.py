"""Bayou batch 1 - small swimmers (topminnows, killifish, minnows, darter, small sunfish), defined from species names only.
v5 Cel-Shading Redesign: Unique silhouettes per species (no KILL/MIN archetypes), zero dithering (PILOT_DITH=0.0),
clean cel-shaded palettes with distinct markings, high contrast against tea-dark olive bayou water."""
import numpy as np
import pal; pal.use('by')
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from pal import ramp
from v3h import scatter, fin_spots

ALL = ['bantam_sunfish', 'flier', 'pirate_perch', 'sailfin_shiner', 'blackstripe_topminnow', 'golden_topminnow', 'bluefin_killifish',
       'rainwater_killifish', 'least_killifish', 'western_mosquitofish', 'brook_silverside', 'pugnose_minnow', 'taillight_shiner', 'cypress_darter']

def make_bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.84, 0.84)):
    return [(b1[0], b1[1], back), (b2[0], b2[1], flank), (1.01, 1.01, belly)]

def np_r(a, b, n):
    return np.linspace(a, b, n)

def bantam_sunfish():
    # 1. Bantam Sunfish: Lepomis symmetricus - small deep rounded disc, olive-green with dark spots/bars, plain black ear spot, rounded tail
    P = [
        (0.00, .32, -.30),
        (0.12, .48, -.46),
        (0.28, .86, -.84),
        (0.48, 1.0, -.98),
        (0.64, 1.0, -.96),
        (0.78, .88, -.82),
        (0.88, .64, -.56),
        (0.96, .36, -.28),
        (1.00, .10, -.10)
    ]
    back  = ['#1e2416', '#343c24', '#4e5a36', '#6e7e4c', '#98ac6c', '#cadcaa']
    flank = ['#262816', '#424424', '#666a36', '#92964e', '#c4c872', '#eceea6']
    belly = ['#2a2c1c', '#464a2c', '#6c7244', '#969e62', '#c6cca8', '#f2f4dc']
    F = Fish('bantam_sunfish', 22, 13.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=16, eye=(0.81, 0.38, 2, '#c85028'))
    B = F.B
    # Plain black ear flap (opercular spot)
    F.marks += [m_spot(B, .74, .36, 1.1, '#12140c')]
    # Dark pepper spots & faint bars
    rng = np.random.RandomState(1)
    for u, t in zip(rng.uniform(.16, .70, 14), rng.uniform(.16, .76, 14)):
        F.marks += [m_spot(B, u, t, 0.45, '#202414')]
    for u in (.24, .42, .60):
        F.marks += [m_bar(B, u, 1.6, .08, .86, -1)]
    # Fins: soft dorsal carries dark blotch at rear base
    d = dorsal(B, .16, .66, 4.4, 'round', col='#92964e', lean=0.2, n=14)
    d['band'] = [(lambda X, Y, B=B: (X > .16 * B.L) & (X < .30 * B.L) & (Y < B.top(np.clip(X, 0, B.L)) + 2.2), '#12140c')]
    a = anal(B, .14, .42, 3.8, 'round', col='#969e62', n=10)
    c = caudal(B, 'round', 6.0, col='#92964e')
    pel = pelvic(B, .60, 3.2, col='#969e62')
    pec = pectoral(B, .72, .58, 3.6, col='#c4c872')
    F.fins += [c, d, a, pel, pec]
    F.gill = (.74, .22, .85, 1.3)
    F.mouth = (.50, 1.2)
    return F

def flier():
    # 2. Flier: Centrarchus macropterus - round compressed disc, olive-silver, huge symmetrical dorsal/anal, ocellus eyespot on rear dorsal
    P = [
        (0.00, .34, -.34),
        (0.12, .56, -.54),
        (0.28, .90, -.88),
        (0.46, 1.0, -1.0),
        (0.62, 1.0, -.98),
        (0.76, .90, -.86),
        (0.86, .68, -.64),
        (0.94, .42, -.40),
        (0.98, .22, -.26),
        (1.00, .08, -.16)
    ]
    back  = ['#20241c', '#363c30', '#525a48', '#748068', '#9ea892', '#cad6be']
    flank = ['#282c22', '#444a3a', '#68725a', '#94a080', '#c2ceb0', '#e6eedc']
    belly = ['#2e322a', '#4c5244', '#727a68', '#9ea694', '#cbd4c4', '#f4f8f0']
    F = Fish('flier', 26, 15.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=15, eye=(0.81, 0.38, 2, '#d4a848'))
    B = F.B
    # Teardrop under eye
    F.marks += [m_stripe(B, .78, .84, [(.78, .48), (.84, .90)], 1.1, '#141610')]
    # Rows of dashed dots forming lines along sides
    for k, t in enumerate((.22, .34, .46, .58, .70, .82)):
        F.marks += [m_dash(B, .10, .72, t, 0.8, '#262a1c', 1.8, 0.8, off=k * 0.9)]
    # Symmetrical huge dorsal and anal fins
    d = dorsal(B, .14, .64, 6.4, 'round', col='#94a080', lean=0.4, n=14)
    # Orange-ringed black ocellus eyespot on rear dorsal
    d['band'] = [
        (lambda X, Y, B=B: ((X - .22 * B.L) ** 2 + (Y - B.top(.22 * B.L) - 2.6) ** 2) < 1.4, '#141410'),
        (lambda X, Y, B=B: ((X - .22 * B.L) ** 2 + (Y - B.top(.22 * B.L) - 2.6) ** 2) < 3.4, '#f07820')
    ]
    a = anal(B, .10, .44, 6.2, 'round', col='#94a080', lean=0.4, n=14)
    c = caudal(B, 'emarg', 7.0, col='#94a080')
    pel = pelvic(B, .60, 3.6, col='#c2ceb0')
    pec = pectoral(B, .72, .58, 4.2, col='#cbd4c4')
    F.fins += [c, d, a, pel, pec]
    F.gill = (.74, .20, .85, 1.4)
    F.mouth = (.42, 1.4)
    return F

def pirate_perch():
    # 3. Pirate Perch: Aphredoderus sayanus - stout big-headed, slate purple-brown peppered dark, tail bar & eye teardrop
    P = [
        (0.00, .40, -.38),
        (0.12, .54, -.52),
        (0.30, .86, -.84),
        (0.50, 1.0, -.98),
        (0.68, 1.0, -.98),
        (0.82, .92, -.90),
        (0.90, .72, -.68),
        (0.96, .46, -.44),
        (1.00, .18, -.26)
    ]
    back  = ['#221820', '#382634', '#543a4e', '#76526e', '#9e7294', '#cca0c2']
    flank = ['#281e26', '#423240', '#644c60', '#8c6c86', '#b694b0', '#e0c4dc']
    belly = ['#2c242c', '#463a46', '#6a5a6a', '#948294', '#c0b0c0', '#eedeee']
    F = Fish('pirate_perch', 26, 11.2, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=18, eye=(0.82, 0.38, 2, '#c49a5e'))
    B = F.B
    # Pepper spots
    rng = np.random.RandomState(4)
    for u, t in zip(rng.uniform(.08, .90, 26), rng.uniform(.10, .80, 26)):
        F.marks += [m_spot(B, u, t, 0.45, '#181216')]
    # Black vertical bar at tail base
    F.marks += [m_bar(B, .03, 1.6, .06, .94, '#141014')]
    # Teardrop under eye
    F.marks += [m_stripe(B, .80, .86, [(.80, .50), (.86, .92)], 1.0, '#141014')]
    # Fins: single dorsal with spines in front, slightly notched tail
    c = caudal(B, 'emarg', 6.0, col='#8c6c86')
    d = dorsal(B, .28, .58, 3.8, 'round', col='#8c6c86', lean=0.3, n=10)
    a = anal(B, .16, .34, 3.0, 'round', col='#8c6c86', n=8)
    pel = pelvic(B, .56, 2.6, col='#b694b0')
    pec = pectoral(B, .74, .58, 3.4, col='#c0b0c0')
    F.fins += [c, d, a, pel, pec]
    F.gill = (.76, .22, .85, 1.4)
    F.mouth = (.56, 1.6)
    return F

def sailfin_shiner():
    # 4. Sailfin Shiner: Pteronotropis hypselopterus - deep-bodied minnow, arched back, brilliant golden-amber dorsal stripe, metallic steel-blue lateral band, high triangular dorsal sail
    P = [
        (0.00, .26, -.24),
        (0.12, .44, -.38),
        (0.28, .80, -.74),
        (0.48, 1.0, -.92),
        (0.66, .94, -.88),
        (0.80, .74, -.68),
        (0.88, .50, -.42),
        (0.96, .26, -.20),
        (1.00, .08, -.08)
    ]
    back  = ['#221608', '#3e280e', '#664216', '#a06a24', '#d89434', '#f8c668']
    flank = ['#10161e', '#1a2432', '#28384c', '#3e546c', '#607c96', '#94b4cc']
    belly = ['#28221e', '#423832', '#685a52', '#968478', '#c49a90', '#f4ded6']
    F = Fish('sailfin_shiner', 26, 8.8, P, make_bands(back, flank, belly, (0.30, 0.35), (0.76, 0.80)), tilt=16, eye=(0.84, 0.40, 2, '#e8aa34'))
    B = F.B
    # Brilliant golden-yellow stripe along dorsum just above dark lateral band
    F.marks += [m_stripe(B, .24, .32, .08, .90, '#f4b83c')]
    F.marks += [m_stripe(B, .34, .74, .08, .92, '#141c28')]
    # Dusky spot at caudal base
    F.marks += [m_spot(B, .03, .50, 1.2, '#0e141c')]
    # High sail dorsal fin with amber base and dark dusky edge
    d = dorsal(B, .34, .64, 7.8, shape='sail', col='#dc8c28', lean=0.65, alpha=(235, 170), rim='#241c14', n=11)
    c = caudal(B, shape='fork', ln=6.6, spread=10.2, col='#d48428', rim='#38281a')
    a = anal(B, .18, .40, 3.6, shape='tri', col='#d8a864', lean=0.55, n=8)
    pel = pelvic(B, .50, 3.0, col='#e0b884')
    pec = pectoral(B, .76, .58, 3.4, col='#ebd0b0')
    F.fins += [c, d, a, pel, pec]
    F.gill = (.76, .26, .85, 1.2)
    F.mouth = (.48, 0.8)
    return F

def blackstripe_topminnow():
    # 5. Blackstripe Topminnow: Fundulus notatus - slender flat-headed surface killifish, broad black stripe snout to tail, shiny gold head spot
    P = [
        (0.00, .32, -.32),
        (0.12, .44, -.42),
        (0.30, .74, -.74),
        (0.50, .92, -.96),
        (0.68, .96, -.92),
        (0.82, .84, -.78),
        (0.90, .64, -.52),
        (0.96, .40, -.28),
        (1.00, .18, -.06)
    ]
    back  = ['#222416', '#383a24', '#545836', '#767c4e', '#a0a86c', '#d0d89c']
    flank = ['#2a2c1e', '#444630', '#666a4a', '#8e946a', '#bcc296', '#e8eec6']
    belly = ['#2e3024', '#484c3c', '#6c705a', '#949a80', '#c2c8b0', '#f2f6e6']
    F = Fish('blackstripe_topminnow', 26, 7.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=22, eye=(0.82, 0.38, 2, '#d0c896'))
    B = F.B
    # Broad black stripe from snout to tail
    F.marks += [m_stripe(B, .02, 1.0, [(0, .52), (.8, .50), (1, .46)], 1.6, '#12120a')]
    # Lưng chấm tối
    for u in np_r(.12, .70, 6):
        F.marks += [m_spot(B, u, .20, 0.45, '#3a3a24')]
    # Shiny gold spot on top of head
    F.marks += [m_spot(B, .88, .04, 0.8, '#ffe258')]
    # Vây
    c = caudal(B, 'round', 5.4, col='#8e946a')
    d = dorsal(B, .22, .40, 3.2, 'round', col='#8e946a', n=8)
    a = anal(B, .20, .40, 3.0, 'round', col='#8e946a', n=8)
    pel = pelvic(B, .50, 2.0, col='#bcc296')
    pec = pectoral(B, .76, .58, 2.8, col='#c2c8b0')
    F.fins += [c, d, a, pel, pec]
    F.mouth = (.30, 1.4)
    return F

def golden_topminnow():
    # 6. Golden Topminnow: Fundulus chrysotus - stocky olive-gold, glittering brass flecks, rows of red-brown spots, gold spot on head
    P = [
        (0.00, .34, -.34),
        (0.12, .46, -.44),
        (0.30, .78, -.78),
        (0.50, .96, -.98),
        (0.68, .98, -.94),
        (0.82, .86, -.80),
        (0.90, .66, -.56),
        (0.96, .44, -.32),
        (1.00, .20, -.08)
    ]
    back  = ['#282410', '#423c1c', '#645a2c', '#8e803e', '#bead56', '#edd874']
    flank = ['#302a14', '#4e4420', '#746630', '#a49046', '#d6be60', '#fae486']
    belly = ['#342e18', '#524a26', '#7a703c', '#a89c56', '#d8cc80', '#faf2b4']
    F = Fish('golden_topminnow', 25, 8.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=22, eye=(0.82, 0.38, 2, '#f0d068'))
    B = F.B
    # Glittering brassy/gold flecks
    rng = np.random.RandomState(7)
    for u, t in zip(rng.uniform(.10, .80, 14), rng.uniform(.20, .70, 14)):
        F.marks += [m_spot(B, u, t, 0.50, '#fff28a')]
    # Red-brown spots
    for u, t in zip(rng.uniform(.10, .70, 9), rng.uniform(.30, .75, 9)):
        F.marks += [m_spot(B, u, t, 0.45, '#c44826')]
    # Shiny gold spot on top of head
    F.marks += [m_spot(B, .88, .04, 0.8, '#fff080')]
    # Vây tròn có chấm đỏ cam
    fin_col = '#d6be60'
    c = caudal(B, 'round', 5.4, col=fin_col)
    d = dorsal(B, .22, .40, 3.2, 'round', col=fin_col, n=8)
    a = anal(B, .20, .40, 3.0, 'round', col=fin_col, n=8)
    for f in (c, d, a):
        f['band'] = [(lambda X, Y: (np.round(X * 1.3) + np.round(Y * 1.3)) % 4 == 0, '#c44826')]
    pel = pelvic(B, .50, 2.0, col='#d8cc80')
    pec = pectoral(B, .76, .58, 2.8, col='#faf2b4')
    F.fins += [c, d, a, pel, pec]
    F.mouth = (.30, 1.4)
    return F

def bluefin_killifish():
    # 7. Bluefin Killifish: Lucania goodei - slender zigzag stripe, brilliant blue dorsal/anal edged black, fiery red-orange tail base
    P = [
        (0.00, .32, -.32),
        (0.12, .42, -.42),
        (0.30, .74, -.74),
        (0.50, .92, -.96),
        (0.68, .96, -.94),
        (0.82, .84, -.78),
        (0.90, .64, -.52),
        (0.96, .40, -.28),
        (1.00, .18, -.06)
    ]
    back  = ['#242216', '#3c3824', '#5a5436', '#7e764e', '#a89e6c', '#d6cb92']
    flank = ['#2a281e', '#444030', '#66604a', '#8e886a', '#b8b292', '#e4dec0']
    belly = ['#2e2c24', '#484438', '#6a6454', '#928c78', '#beb8a4', '#eeeae0']
    F = Fish('bluefin_killifish', 22, 6.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=22, eye=(0.82, 0.40, 2, '#d4cca0'))
    B = F.B
    # Dark zigzag stripe from snout to tail
    F.marks += [m_stripe(B, .02, .98, [(u, .50 + (.08 if k % 2 else -.08)) for k, u in enumerate(np_r(0, 1, 11))], 1.4, '#16140e')]
    # Red-orange caudal tail base
    c = caudal(B, 'round', 5.0, col='#e65426', sig=True)
    # Brilliant sapphire blue dorsal and anal fins edged in jet-black
    blue = '#1e88e5'
    d = dorsal(B, .22, .44, 3.4, 'round', col=blue, n=8, sig=True)
    d['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.3, '#10141a')]
    a = anal(B, .20, .42, 3.2, 'round', col=blue, n=8, sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.1, '#10141a')]
    pel = pelvic(B, .50, 1.8, col='#b8b292')
    pec = pectoral(B, .76, .58, 2.6, col='#beb8a4')
    F.fins += [c, d, a, pel, pec]
    F.mouth = (.30, 1.2)
    return F

def rainwater_killifish():
    # 8. Rainwater Killifish: Lucania parva - fairly deep killifish, straw-olive crosshatched scales, orange dorsal/anal edged black, black spot on dorsal
    P = [
        (0.00, .36, -.36),
        (0.12, .48, -.48),
        (0.30, .82, -.84),
        (0.50, .98, -1.0),
        (0.66, .98, -.96),
        (0.80, .86, -.80),
        (0.90, .64, -.56),
        (0.96, .42, -.32),
        (1.00, .20, -.10)
    ]
    back  = ['#242216', '#3c3824', '#585236', '#7c744e', '#a69c6c', '#d6ca94']
    flank = ['#2a261a', '#443e2a', '#665e40', '#8e845c', '#bcaf80', '#ebdcae']
    belly = ['#2e2c20', '#484434', '#6a644e', '#928c70', '#c0baa0', '#eee8d4']
    F = Fish('rainwater_killifish', 22, 8.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=22, eye=(0.82, 0.38, 2, '#d2c696'))
    B = F.B
    # Crosshatched scale margins
    for k, t in enumerate((.20, .32, .44, .56, .68)):
        F.marks += [m_dash(B, .06, .78, t, 0.7, '#423c26', 1.6, 0.7, off=k * 0.8)]
    # Orange-tinted dorsal and anal edged black, dark spot at front of dorsal
    fin_col = '#f09838'
    d = dorsal(B, .24, .44, 3.4, 'round', col=fin_col, n=8, sig=True)
    d['band'] = [
        (lambda X, Y, B=B: (X > .38 * B.L), '#12120e'),
        (lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.5, '#12120e')
    ]
    a = anal(B, .20, .40, 3.0, 'round', col=fin_col, n=8, sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.3, '#12120e')]
    c = caudal(B, 'round', 5.0, col='#bcaf80')
    pel = pelvic(B, .50, 2.0, col='#c0baa0')
    pec = pectoral(B, .76, .58, 2.8, col='#eee8d4')
    F.fins += [c, d, a, pel, pec]
    F.mouth = (.32, 1.2)
    return F

def least_killifish():
    # 9. Least Killifish: Heterandria formosa - tiniest fish, olive-tan, dark lateral stripe crossed by faint bars, black spot at dorsal base
    P = [
        (0.00, .30, -.30),
        (0.12, .42, -.40),
        (0.30, .72, -.74),
        (0.50, .92, -.96),
        (0.68, .96, -.92),
        (0.82, .84, -.78),
        (0.90, .62, -.50),
        (0.96, .38, -.26),
        (1.00, .16, -.06)
    ]
    back  = ['#222014', '#383422', '#524c32', '#726a48', '#9a8e64', '#c6b886']
    flank = ['#282418', '#403a26', '#5e563a', '#827854', '#ac9e72', '#d8ca9a']
    belly = ['#2c281e', '#444030', '#625c48', '#867e64', '#b0a88c', '#ded8c0']
    F = Fish('least_killifish', 15, 5.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=24, eye=(0.82, 0.40, 1, '#d0c89c'))
    B = F.B
    # Lateral stripe crossed by 5 faint bars
    F.marks += [m_stripe(B, .04, .90, .50, 0.9, '#1e1c12')]
    for u in np_r(.16, .66, 5):
        F.marks += [m_bar(B, u, 0.6, .30, .76, -1)]
    # Dark spot at base of dorsal fin
    d = dorsal(B, .34, .50, 2.4, 'round', col='#ac9e72', n=6)
    d['band'] = [(lambda X, Y, B=B: Y < B.top(np.clip(X, 0, B.L)) + 1.2, '#14140e')]
    a = anal(B, .28, .40, 2.0, 'round', col='#ac9e72', n=5)
    c = caudal(B, 'round', 3.6, col='#ac9e72')
    pec = pectoral(B, .76, .58, 2.0, col='#b0a88c')
    F.fins += [c, d, a, pec]
    F.mouth = (.32, 0.8)
    return F

def western_mosquitofish():
    # 10. Western Mosquitofish: Gambusia affinis (female) - plump belly, translucent grey-olive, black teardrop, dark gravid spot above anal
    P = [
        (0.00, .34, -.34),
        (0.12, .44, -.46),
        (0.30, .74, -.86),
        (0.50, .90, -1.0),
        (0.66, .96, -.98),
        (0.80, .88, -.80),
        (0.90, .68, -.56),
        (0.96, .44, -.30),
        (1.00, .22, -.08)
    ]
    back  = ['#22241e', '#383c32', '#52584a', '#747c6a', '#9ca490', '#c8d2bc']
    flank = ['#282c24', '#40463c', '#5e6658', '#848e7e', '#acb6a6', '#d8e2d4']
    belly = ['#2c3028', '#444a42', '#646c62', '#8c948a', '#b8c0b6', '#eef2ec']
    F = Fish('western_mosquitofish', 20, 7.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=22, eye=(0.82, 0.38, 2, '#d4d8c8'))
    B = F.B
    # Dark teardrop under eye
    F.marks += [m_stripe(B, .80, .86, [(.80, .52), (.86, .92)], 0.9, '#141812')]
    # Black gravid spot above anal fin
    F.marks += [m_spot(B, .40, .74, 1.2, '#141812')]
    # Faint scale dashes
    for k, t in enumerate((.22, .36, .50)):
        F.marks += [m_dash(B, .10, .72, t, 0.6, -1, 1.6, 0.7, off=k * 0.8)]
    # Tail with rows of tiny dots
    tail = caudal(B, 'round', 4.8, col='#acb6a6')
    tail['band'] = [(lambda X, Y: (np.round(X * 1.2) % 2 == 0) & (np.round(Y * 1.2) % 2 == 0), '#42483c')]
    d = dorsal(B, .24, .38, 2.8, 'round', col='#acb6a6', n=6)
    a = anal(B, .30, .42, 2.6, 'round', col='#acb6a6', n=6)
    pel = pelvic(B, .54, 1.8, col='#b8c0b6')
    pec = pectoral(B, .76, .58, 2.4, col='#eef2ec')
    F.fins += [tail, d, a, pel, pec]
    F.mouth = (.30, 1.0)
    return F

def brook_silverside():
    # 11. Brook Silverside: Labidesthes sicculus - very slender arrow-like, glassy pale green, bright silver stripe, beak-like snout, forked tail
    P = [
        (0.00, .28, -.28),
        (0.12, .38, -.38),
        (0.30, .72, -.74),
        (0.50, .92, -.96),
        (0.66, .96, -.94),
        (0.78, .82, -.78),
        (0.86, .58, -.52),
        (0.93, .38, -.32),
        (0.97, .24, -.20),
        (1.00, .10, -.08)
    ]
    back  = ['#1e261e', '#303e30', '#485c48', '#668066', '#8eaa8e', '#bedcbd']
    flank = ['#242e24', '#384838', '#526852', '#729072', '#9cbca0', '#d0ecd4']
    belly = ['#2a342c', '#404e44', '#5c6e62', '#80968a', '#aec4be', '#e2f4ee']
    F = Fish('brook_silverside', 30, 6.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=20, eye=(0.82, 0.42, 2, '#e0eee4'))
    B = F.B
    # Bright silver reflective mid-lateral stripe
    F.marks += [m_stripe(B, .04, .80, [(0, .48), (.8, .44)], 1.3, '#ffffff')]
    # Darker blue-green accent line above silver stripe
    F.marks += [m_stripe(B, .04, .78, [(0, .36), (.78, .32)], 0.8, '#445844')]
    # Fins: two small dorsals, long sickle anal, deeply forked tail
    c = caudal(B, 'deepfork', 6.0, col='#9cbca0')
    d1 = dorsal(B, .46, .54, 2.2, 'tri', col='#9cbca0', lean=0.4, n=4)
    d2 = dorsal(B, .24, .36, 2.6, 'tri', col='#9cbca0', lean=0.6, n=5)
    a = anal(B, .14, .46, 2.8, 'long', col='#aec4be', n=12)
    pel = pelvic(B, .54, 1.8, col='#aec4be')
    pec = pectoral(B, .78, .44, 3.0, ang=-15, col='#e2f4ee')
    F.fins += [c, d1, d2, a, pel, pec]
    F.mouth = (.42, 2.0)
    return F

def pugnose_minnow():
    # 12. Pugnose Minnow: Opsopoeodus emiliae - small minnow with vertical upturned pug-nose mouth, silvery-olive, dark dorsal band
    P = [
        (0.00, .30, -.30),
        (0.12, .40, -.40),
        (0.30, .72, -.72),
        (0.50, .94, -.92),
        (0.66, .98, -.96),
        (0.80, .88, -.84),
        (0.88, .66, -.60),
        (0.94, .40, -.34),
        (1.00, .14, -.10)
    ]
    back  = ['#22241a', '#383a2c', '#545842', '#767c5e', '#a0a682', '#d0d8ae']
    flank = ['#282c20', '#424634', '#626850', '#8a9272', '#b6c098', '#e4eec4']
    belly = ['#2c3026', '#464c3e', '#68705e', '#909a84', '#bec6b0', '#f0f6e4']
    F = Fish('pugnose_minnow', 24, 7.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=22, eye=(0.84, 0.40, 2, '#d6d8c4'))
    B = F.B
    # Dusky mid-lateral stripe
    F.marks += [m_stripe(B, .04, .90, [(0, .50), (.9, .48)], 1.1, '#2c3022')]
    # Dark-edged back scale dashes
    for k, t in enumerate((.14, .26)):
        F.marks += [m_dash(B, .10, .70, t, 0.6, '#3e4430', 1.6, 0.7, off=k * 0.8)]
    # Dorsal with dark band across middle
    d = dorsal(B, .42, .58, 3.6, 'tri', col='#b6c098', lean=0.5, n=6)
    d['band'] = [(lambda X, Y, B=B: np.abs(Y - B.top(np.clip(X, 0, B.L)) - 1.8) < 0.7, '#141610')]
    a = anal(B, .20, .32, 2.6, 'tri', col='#b6c098', n=6)
    c = caudal(B, 'fork', 6.0, col='#b6c098')
    pel = pelvic(B, .50, 2.0, col='#bec6b0')
    pec = pectoral(B, .78, .58, 2.8, col='#f0f6e4')
    F.fins += [c, d, a, pel, pec]
    F.mouth = (.26, 0.8)
    return F

def taillight_shiner():
    # 13. Taillight Shiner: Notropis maculatus - slender rosy-red flush, bold round black spot at tail base (taillight), reddish fins
    P = [
        (0.00, .28, -.28),
        (0.12, .40, -.40),
        (0.30, .72, -.70),
        (0.50, .94, -.92),
        (0.66, .98, -.96),
        (0.80, .88, -.84),
        (0.88, .66, -.60),
        (0.94, .40, -.34),
        (1.00, .14, -.10)
    ]
    back  = ['#261a18', '#3e2c28', '#5c423c', '#805e56', '#aa8076', '#d6aaa0']
    flank = ['#301e1c', '#4e302c', '#744842', '#a2665e', '#cf8a80', '#f4b4aa']
    belly = ['#342422', '#523a36', '#785652', '#a47872', '#d0a29c', '#f8d2cc']
    F = Fish('taillight_shiner', 26, 7.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=22, eye=(0.84, 0.40, 2, '#d8b8a8'))
    B = F.B
    # Dusky lateral stripe
    F.marks += [m_stripe(B, .08, .90, [(0, .48), (.9, .46)], 0.9, '#3a2420')]
    # Big round black taillight spot at caudal base
    F.marks += [m_spot(B, .05, .48, 1.6, '#100a08')]
    # Rosy-red fins
    red_fin = '#e64c38'
    c = caudal(B, 'fork', 6.2, col=red_fin, sig=True)
    d = dorsal(B, .42, .56, 3.4, 'tri', col=red_fin, lean=0.5, n=6, sig=True)
    a = anal(B, .20, .32, 2.6, 'tri', col=red_fin, n=6, sig=True)
    pel = pelvic(B, .50, 2.0, col='#cf8a80')
    pec = pectoral(B, .78, .58, 2.8, col='#f4b4aa')
    F.fins += [c, d, a, pel, pec]
    F.mouth = (.40, 1.0)
    return F

def cypress_darter():
    # 14. Cypress Darter: Etheostoma proeliare - straw-olive, 9 dark dashes along side, saddles, teardrop, row of red spots on spiny dorsal, big fan pectorals
    P = [
        (0.00, .32, -.32),
        (0.12, .42, -.40),
        (0.30, .78, -.72),
        (0.50, .96, -.88),
        (0.66, 1.0, -.92),
        (0.80, .84, -.78),
        (0.90, .58, -.50),
        (0.96, .32, -.26),
        (1.00, .08, -.08)
    ]
    back  = ['#241e12', '#3a321e', '#564a2e', '#7a6a42', '#a4905c', '#d2be84']
    flank = ['#2a2416', '#423a24', '#625636', '#8a7a50', '#b8a670', '#e4d29a']
    belly = ['#2e281a', '#46402c', '#686044', '#908662', '#c0b490', '#eee4c2']
    F = Fish('cypress_darter', 20, 7.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=22, eye=(0.80, 0.36, 2, '#d0ba78'))
    B = F.B
    d_col = '#221a0e'
    # 9 dark dashes along side
    for u in np_r(.08, .72, 9):
        F.marks += [m_spot(B, u, .52, 0.70, d_col, aspect=1.4)]
    # Dark saddles along back
    for u in (.24, .42, .60):
        F.marks += [m_spot(B, u, .10, 0.60, d_col)]
    # Teardrop under eye
    F.marks += [m_bar(B, .85, .90, .55, .95, d_col, lean=0.8)]
    # First dorsal with row of bright red-orange spots
    d1 = dorsal(B, .48, .66, 2.8, 'spiny', col='#b8a670', lean=0.3, n=8)
    d1['band'] = [(lambda X, Y, B=B: np.abs(Y - B.top(np.clip(X, 0, B.L)) - 1.3) < 0.6, '#e64c24')]
    d2 = dorsal(B, .22, .44, 2.6, 'round', col='#b8a670', lean=0.4, n=8)
    a = anal(B, .22, .36, 2.2, 'round', col='#c0b490')
    c = caudal(B, 'round', 4.6, col='#b8a670')
    pel = pelvic(B, .60, 2.2, col='#c0b490')
    pec = pectoral(B, .74, .50, 3.6, width=0.55, col='#c4b896')
    F.fins += [c, d1, d2, a, pel, pec]
    F.mouth = (.55, 0.9)
    return F

SCENE = {
    'bantam_sunfish': dict(band=(100, 230), speed=14, fps=8, crowd=55),
    'flier': dict(band=(60, 220), speed=16, fps=8, crowd=65),
    'pirate_perch': dict(band=(170, 256), speed=10, fps=7, crowd=55, rest=(2.0, 5.0)),
    'sailfin_shiner': dict(band=(40, 200), speed=24, fps=10, crowd=50),
    'blackstripe_topminnow': dict(band=(0, 70), speed=22, fps=9, crowd=50),
    'golden_topminnow': dict(band=(0, 80), speed=20, fps=9, crowd=50),
    'bluefin_killifish': dict(band=(40, 180), speed=20, fps=9, crowd=45),
    'rainwater_killifish': dict(band=(30, 170), speed=20, fps=9, crowd=45),
    'least_killifish': dict(band=(20, 150), speed=16, fps=10, crowd=35),
    'western_mosquitofish': dict(band=(0, 80), speed=22, fps=10, crowd=40),
    'brook_silverside': dict(band=(0, 90), speed=30, fps=9, crowd=55),
    'pugnose_minnow': dict(band=(60, 200), speed=24, fps=9, crowd=50),
    'taillight_shiner': dict(band=(40, 190), speed=26, fps=9, crowd=50),
    'cypress_darter': dict(band=(200, 258), speed=12, fps=8, crowd=40, rest=(1.0, 3.0)),
}
