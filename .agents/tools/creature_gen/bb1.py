"""Billabong batch 1 - rainbowfish, blue-eyes, glassfish, gudgeons, hardyhead; defined from species names only.
v5 Cel-Shading Redesign: Unique silhouettes per species (no RAIN/SLIM/GUD templates), zero dithering (PILOT_DITH=0.0),
clean cel-shaded palettes with distinct markings, high contrast against tea-and-teal billabong water."""
import numpy as np
import pal; pal.use('bb')
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from pal import ramp
from v3h import scatter, fin_spots

ALL = ['checkered_rainbowfish', 'western_rainbowfish', 'exquisite_rainbowfish', 'black_banded_rainbowfish', 'delicate_blue_eye', 'pacific_blue_eye',
       'spotted_blue_eye', 'sailfin_glassfish', 'empire_gudgeon', 'purple_spotted_gudgeon', 'midgleys_carp_gudgeon', 'fly_specked_hardyhead']

def make_bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.84, 0.84)):
    return [(b1[0], b1[1], back), (b2[0], b2[1], flank), (1.01, 1.01, belly)]

def np_r(a, b, n):
    return np.linspace(a, b, n)

def checkered_rainbowfish():
    # 1. Checkered Rainbowfish: deep arched diamond disc, silvery-olive to brass with checkered scale margins, yellow-orange fins with red margins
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
    back  = ['#1e2416', '#343c24', '#4e5a36', '#6e7e4c', '#9cb070', '#d0e2aa']
    flank = ['#282a14', '#444622', '#686a34', '#94964c', '#c4c66e', '#eceda2']
    belly = ['#2c2e1a', '#484c2a', '#6c703e', '#969c58', '#c4caa4', '#f0f4da']
    F = Fish('checkered_rainbowfish', 26, 11.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=18, eye=(0.82, 0.40, 2, '#d8bc50'))
    B = F.B
    # Checkered scale margin dashes
    chk_col = '#1a1c0e'
    for u_c, t_c in ((.22, .48), (.34, .60), (.46, .45), (.58, .62), (.70, .50)):
        F.marks += [m_dash(B, u_c, u_c + .10, t_c, 0.8, chk_col, period=2.0, on=1.2)]
    # Double dorsal: small first dorsal, long second dorsal and anal with red rim
    d1 = dorsal(B, .46, .58, 3.2, 'tri', col='#c4c66e', lean=0.4, n=6, sig=True)
    d2 = dorsal(B, .08, .40, 4.0, 'flat', col='#c4c66e', lean=0.4, n=14, sig=True)
    d2['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.4, '#d82818')]
    a = anal(B, .06, .48, 3.6, 'long', col='#c4c66e', lean=0.4, n=16, sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.2, '#d82818')]
    c = caudal(B, 'fork', 7.0, col='#c4c66e', sig=True)
    c['band'] = [(lambda X, Y: np.abs(Y) > 3.6, '#d82818')]
    pel = pelvic(B, .52, 2.8, col='#d82818', sig=True)
    pec = pectoral(B, .78, .62, 3.2, col='#c4caa4')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def western_rainbowfish():
    # 2. Western Rainbowfish: streamlined rainbowfish, golden-silver with dark mid-lateral stripe and thin orange-red stripes, bold red fins
    P = [
        (0.00, .30, -.28),
        (0.12, .46, -.44),
        (0.28, .80, -.78),
        (0.48, .98, -.94),
        (0.64, .98, -.92),
        (0.78, .86, -.80),
        (0.88, .62, -.54),
        (0.96, .34, -.26),
        (1.00, .10, -.08)
    ]
    back  = ['#221c10', '#3a301c', '#56462a', '#7a643c', '#aa8e58', '#dec690']
    flank = ['#2a2212', '#46381e', '#6a5630', '#947a46', '#c6a664', '#f2d89e']
    belly = ['#2e281a', '#4c422c', '#726444', '#9e8c60', '#ccbe94', '#f6eed6']
    F = Fish('western_rainbowfish', 26, 10.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=18, eye=(0.82, 0.40, 2, '#d8bc50'))
    B = F.B
    # Dark mid-lateral stripe
    F.marks += [m_stripe(B, .02, .86, [(.02, .50), (.86, .48)], 1.5, '#16120a')]
    # Thin orange-red pin-stripes between scale rows
    red_pin = '#dc4c24'
    F.marks += [m_stripe(B, .08, .80, [(.08, .34), (.80, .32)], 0.8, red_pin)]
    F.marks += [m_stripe(B, .08, .76, [(.08, .64), (.76, .64)], 0.8, red_pin)]
    # Bold solid red fins
    red_fin = '#d82818'
    d1 = dorsal(B, .46, .56, 3.0, 'tri', col=red_fin, lean=0.4, n=6, sig=True)
    d2 = dorsal(B, .08, .40, 3.8, 'flat', col=red_fin, lean=0.4, n=12, sig=True)
    a = anal(B, .06, .46, 3.4, 'long', col=red_fin, lean=0.4, n=14, sig=True)
    c = caudal(B, 'fork', 6.8, col=red_fin, sig=True)
    pel = pelvic(B, .52, 2.6, col=red_fin, sig=True)
    pec = pectoral(B, .78, .62, 3.0, col='#c6a664')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def exquisite_rainbowfish():
    # 3. Exquisite Rainbowfish: slender iridescent blue-silver body, sharp jet-black mid-lateral stripe, yellow fins with crimson edges
    P = [
        (0.00, .28, -.26),
        (0.12, .42, -.40),
        (0.28, .74, -.70),
        (0.48, .92, -.88),
        (0.64, .94, -.88),
        (0.78, .82, -.76),
        (0.88, .58, -.50),
        (0.96, .30, -.22),
        (1.00, .08, -.06)
    ]
    back  = ['#16202c', '#243446', '#385068', '#527090', '#769ac0', '#adc6e4']
    flank = ['#1a2430', '#2a3a4c', '#405670', '#5e7c9c', '#86a8cc', '#b8d2ee']
    belly = ['#222a36', '#364254', '#506076', '#72849e', '#9eb0ca', '#cad8ec']
    F = Fish('exquisite_rainbowfish', 25, 9.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=20, eye=(0.82, 0.40, 2, '#d8bc50'))
    B = F.B
    # Sharp jet-black mid-lateral stripe with pale blue highlight above
    F.marks += [m_stripe(B, .02, .88, [(.02, .50), (.88, .48)], 1.4, '#0c1018')]
    F.marks += [m_stripe(B, .08, .82, [(.08, .36), (.82, .36)], 0.8, '#adc6e4')]
    # Yellow fins with crimson red margins
    yel = '#e8c440'
    red = '#d82418'
    d1 = dorsal(B, .46, .56, 2.8, 'tri', col=yel, lean=0.4, n=6, sig=True)
    d2 = dorsal(B, .08, .38, 3.6, 'flat', col=yel, lean=0.4, n=12, sig=True)
    d2['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.2, red)]
    a = anal(B, .06, .44, 3.2, 'long', col=yel, lean=0.4, n=14, sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.0, red)]
    c = caudal(B, 'fork', 6.6, col=yel, sig=True)
    c['band'] = [(lambda X, Y: np.abs(Y) > 3.4, red)]
    pel = pelvic(B, .52, 2.4, col=red, sig=True)
    pec = pectoral(B, .78, .62, 3.0, col='#86a8cc')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def black_banded_rainbowfish():
    # 4. Black Banded Rainbowfish: olive back, golden sides, bold wide black band through midline, orange-yellow fins edged black
    P = [
        (0.00, .30, -.28),
        (0.12, .44, -.42),
        (0.28, .78, -.76),
        (0.48, .96, -.92),
        (0.64, .98, -.92),
        (0.78, .86, -.80),
        (0.88, .62, -.54),
        (0.96, .34, -.24),
        (1.00, .10, -.08)
    ]
    back  = ['#1e1c10', '#34301c', '#4e482c', '#706840', '#9c9260', '#d0c694']
    flank = ['#282210', '#443a1c', '#68582c', '#927e42', '#c4ac60', '#f0dc94']
    belly = ['#2c2818', '#48422c', '#6c6244', '#968a64', '#c6bc96', '#f2ece0']
    F = Fish('black_banded_rainbowfish', 25, 10.2, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=18, eye=(0.82, 0.40, 2, '#d8bc50'))
    B = F.B
    # Bold wide jet-black band through center
    F.marks += [m_stripe(B, 0.0, .90, [(0.0, .50), (.90, .48)], 2.5, '#0e0c06')]
    # Orange-yellow fins with dark outer margins
    yel = '#e0aa34'
    blk = '#14120a'
    d1 = dorsal(B, .46, .56, 3.0, 'tri', col=yel, lean=0.4, n=6, sig=True)
    d2 = dorsal(B, .08, .40, 3.8, 'flat', col=yel, lean=0.4, n=12, sig=True)
    d2['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.4, blk)]
    a = anal(B, .06, .46, 3.4, 'long', col=yel, lean=0.4, n=14, sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.2, blk)]
    c = caudal(B, 'fork', 6.6, col=yel, sig=True)
    c['band'] = [(lambda X, Y: np.abs(Y) > 3.6, blk)]
    pel = pelvic(B, .52, 2.6, col=yel, sig=True)
    pec = pectoral(B, .78, .62, 3.0, col='#c4ac60')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def delicate_blue_eye():
    # 5. Delicate Blue-Eye: tiny translucent golden-olive surface fish, glowing electric blue eye, long pointed first dorsal, yellow/black edged fins
    P = [
        (0.00, .26, -.24),
        (0.12, .38, -.36),
        (0.28, .66, -.64),
        (0.48, .86, -.82),
        (0.66, .90, -.84),
        (0.80, .78, -.70),
        (0.90, .54, -.44),
        (0.96, .28, -.18),
        (1.00, .08, -.06)
    ]
    back  = ['#222014', '#383622', '#545034', '#76724a', '#a4a070', '#dad6a8']
    flank = ['#282616', '#424026', '#62603c', '#8a8656', '#bcb680', '#eee8b8']
    belly = ['#2e2c1c', '#484630', '#6a684c', '#92906e', '#c2c09c', '#f2f0d4']
    F = Fish('delicate_blue_eye', 20, 7.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=22, eye=(0.82, 0.40, 2, '#2ea0f4'))
    B = F.B
    # Fine dark midline thread
    F.marks += [m_stripe(B, .04, .82, [(.04, .50), (.82, .48)], 0.7, '#16140c')]
    # Delicate yellow and black edged fins
    fin_col = '#ded484'
    d1 = dorsal(B, .50, .60, 3.2, 'tri', col=fin_col, lean=0.5, n=5, sig=True)
    d2 = dorsal(B, .10, .36, 2.6, 'round', col=fin_col, lean=0.3, n=8, sig=True)
    a = anal(B, .08, .40, 2.8, 'round', col=fin_col, lean=0.3, n=10, sig=True)
    c = caudal(B, 'fork', 5.2, col=fin_col, sig=True)
    pel = pelvic(B, .54, 2.0, col=fin_col)
    pec = pectoral(B, .80, .60, 2.6, col=fin_col)
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def pacific_blue_eye():
    # 6. Pacific Blue-Eye: golden-honey body, vivid blue eye, extended sail-like dorsal and anal fins banded with black and gold
    P = [
        (0.00, .26, -.24),
        (0.12, .40, -.38),
        (0.28, .70, -.66),
        (0.48, .90, -.86),
        (0.66, .94, -.88),
        (0.80, .80, -.74),
        (0.90, .56, -.48),
        (0.96, .30, -.20),
        (1.00, .08, -.06)
    ]
    back  = ['#241e0e', '#3c3218', '#5c4e28', '#826e3c', '#b49a58', '#e8cc88']
    flank = ['#2a2210', '#44381c', '#68562e', '#947c44', '#c8aa62', '#fad894']
    belly = ['#2e2816', '#4a4026', '#706240', '#9c8c62', '#cebe94', '#f8ecd0']
    F = Fish('pacific_blue_eye', 22, 7.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=22, eye=(0.82, 0.40, 2, '#2ea0f4'))
    B = F.B
    # Tall banner-like dorsal and anal fins banded with black
    fin_yel = '#f6d44a'
    blk = '#18140a'
    d1 = dorsal(B, .48, .58, 4.4, 'sail', col=fin_yel, lean=0.6, n=7, sig=True)
    d1['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.6, blk)]
    d2 = dorsal(B, .08, .36, 3.4, 'round', col=fin_yel, lean=0.4, n=10, sig=True)
    a = anal(B, .06, .44, 3.8, 'sail', col=fin_yel, lean=0.5, n=12, sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.2, blk)]
    c = caudal(B, 'fork', 5.6, col=fin_yel, sig=True)
    c['band'] = [(lambda X, Y: np.abs(Y) > 3.0, blk)]
    pel = pelvic(B, .52, 2.4, col=fin_yel)
    pec = pectoral(B, .80, .60, 2.8, col=fin_yel)
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def spotted_blue_eye():
    # 7. Spotted Blue-Eye (Pseudomugil gertrudae): translucent golden body, dark scale edges, electric blue eye, wide butterfly fins covered in black polka-dots
    P = [
        (0.00, .28, -.26),
        (0.12, .42, -.40),
        (0.28, .72, -.68),
        (0.48, .92, -.88),
        (0.66, .94, -.88),
        (0.80, .82, -.76),
        (0.90, .58, -.50),
        (0.96, .30, -.22),
        (1.00, .08, -.06)
    ]
    back  = ['#201e14', '#363422', '#525036', '#747250', '#a2a076', '#d6d4ae']
    flank = ['#262416', '#3e3c26', '#5c5a3c', '#828058', '#b4b080', '#e8e6be']
    belly = ['#2a281c', '#424030', '#62604c', '#8a8870', '#bab89e', '#eeeccf']
    F = Fish('spotted_blue_eye', 21, 7.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=22, eye=(0.82, 0.40, 2, '#2ea0f4'))
    B = F.B
    # Soft rows of dots on flank
    dot_col = '#2a2618'
    for u_d in (.20, .32, .44, .56, .68):
        F.marks += [m_spot(B, u_d, .40, 0.6, dot_col), m_spot(B, u_d + .06, .60, 0.6, dot_col)]
    # Broad rounded butterfly fins with polka-dots
    yel = '#ecd46c'
    d1 = dorsal(B, .48, .60, 3.6, 'round', col=yel, lean=0.3, n=8, sig=True)
    d1['band'] = [fin_spots([(.52*B.L, B.top(.52*B.L) + 1.8), (.56*B.L, B.top(.56*B.L) + 2.6)], 0.7, '#16140c')]
    d2 = dorsal(B, .08, .38, 3.4, 'round', col=yel, lean=0.3, n=10, sig=True)
    d2['band'] = [fin_spots([(.16*B.L, B.top(.16*B.L) + 1.8), (.28*B.L, B.top(.28*B.L) + 2.2)], 0.7, '#16140c')]
    a = anal(B, .06, .44, 3.2, 'round', col=yel, lean=0.3, n=12, sig=True)
    a['band'] = [fin_spots([(.14*B.L, B.bot(.14*B.L) - 1.8), (.26*B.L, B.bot(.26*B.L) - 2.0)], 0.7, '#16140c')]
    c = caudal(B, 'round', 5.4, col=yel, sig=True)
    pel = pelvic(B, .52, 2.2, col=yel)
    pec = pectoral(B, .80, .60, 3.0, col=yel)
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def sailfin_glassfish():
    # 8. Sailfin Glassfish: deep compressed glassy diamond body, dark internal vertebral column showing, tall spiny sail dorsal edged black, silver belly
    P = [
        (0.00, .30, -.28),
        (0.10, .48, -.46),
        (0.28, .86, -.84),
        (0.46, 1.0, -.98),
        (0.62, 1.0, -.98),
        (0.76, .90, -.86),
        (0.88, .64, -.58),
        (0.95, .38, -.30),
        (1.00, .10, -.08)
    ]
    back  = ['#1e2420', '#323c36', '#4a5850', '#687c72', '#92aa9e', '#c4dad0']
    flank = ['#222a26', '#38443e', '#52625a', '#72887e', '#9cb4aa', '#cedee4']
    belly = ['#28322e', '#404e48', '#5e7068', '#829890', '#b0c4bc', '#e6f2ec']
    F = Fish('sailfin_glassfish', 22, 11.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=16, eye=(0.82, 0.42, 2, '#d8e4dc'))
    B = F.B
    # Visible dark vertebral spine and visceral sac inside glassy body
    F.marks += [m_stripe(B, .18, .82, [(.18, .50), (.82, .50)], 1.2, '#18201c')]
    F.marks += [m_spot(B, .68, .64, 1.6, '#b0c4bc')]  # silvery visceral bag
    # Tall spiny sail dorsal with jet-black leading edge
    blk = '#101614'
    d1 = dorsal(B, .44, .64, 5.2, 'sail', col='#9cb4aa', lean=0.4, n=8, sig=True)
    d1['band'] = [(lambda X, Y, B=B: X > .58 * B.L, blk)]
    d2 = dorsal(B, .08, .36, 3.6, 'round', col='#cedee4', lean=0.3, n=10)
    a = anal(B, .06, .46, 3.8, 'tri', col='#cedee4', lean=0.4, n=12)
    c = caudal(B, 'deepfork', 6.8, col='#cedee4')
    pel = pelvic(B, .50, 2.8, col='#cedee4')
    pec = pectoral(B, .78, .64, 3.2, col='#cedee4')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def empire_gudgeon():
    # 9. Empire Gudgeon: breeding male with humped nape, flame red body, huge rounded dorsals and anal banded red with electric blue-white margin
    P = [
        (0.00, .36, -.34),
        (0.10, .50, -.48),
        (0.28, .84, -.80),
        (0.48, .98, -.96),
        (0.66, 1.0, -.96),
        (0.80, .92, -.88),
        (0.90, .72, -.64),
        (0.96, .44, -.38),
        (1.00, .14, -.12)
    ]
    back  = ['#221610', '#3c2418', '#5e3624', '#864c30', '#b86a42', '#eca072']
    flank = ['#2a180e', '#482414', '#70341c', '#a04824', '#d66230', '#ff9458']
    belly = ['#2e1c12', '#4c2a1a', '#743c24', '#a45432', '#d87244', '#ffa470']
    F = Fish('empire_gudgeon', 24, 9.2, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=16, eye=(0.82, 0.38, 2, '#d8ac44'))
    B = F.B
    # Large rounded tiered fins: flaming red base, black middle band, glowing blue-white outer margin
    red = '#d83018'
    blk = '#140c08'
    glow = '#cce8f8'
    d1 = dorsal(B, .52, .72, 3.8, 'round', col=red, lean=0.2, n=10, sig=True)
    d1['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.8, glow),
                  (lambda X, Y, B=B: (Y > B.top(np.clip(X, 0, B.L)) + 1.8) & (Y <= B.top(np.clip(X, 0, B.L)) + 2.8), blk)]
    d2 = dorsal(B, .14, .46, 4.4, 'round', col=red, lean=0.2, n=14, sig=True)
    d2['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 3.2, glow),
                  (lambda X, Y, B=B: (Y > B.top(np.clip(X, 0, B.L)) + 2.0) & (Y <= B.top(np.clip(X, 0, B.L)) + 3.2), blk)]
    a = anal(B, .12, .48, 4.0, 'round', col=red, lean=0.2, n=14, sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.8, glow),
                 (lambda X, Y, B=B: (Y < B.bot(np.clip(X, 0, B.L)) - 1.8) & (Y >= B.bot(np.clip(X, 0, B.L)) - 2.8), blk)]
    c = caudal(B, 'round', 6.0, col=red, sig=True)
    c['band'] = [(lambda X, Y: np.hypot(X, Y) > 4.6, glow),
                 (lambda X, Y: (np.hypot(X, Y) > 3.2) & (np.hypot(X, Y) <= 4.6), blk)]
    pel = pelvic(B, .52, 2.8, col=red, sig=True)
    pec = pectoral(B, .78, .66, 3.4, col='#d66230')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def purple_spotted_gudgeon():
    # 10. Purple Spotted Gudgeon: stout cylindrical body, rich purple-brown with rows of red-orange and violet spots, 3 oblique facial streaks
    P = [
        (0.00, .38, -.36),
        (0.10, .52, -.50),
        (0.28, .84, -.82),
        (0.48, .98, -.96),
        (0.66, 1.0, -.98),
        (0.80, .92, -.90),
        (0.90, .72, -.68),
        (0.96, .44, -.40),
        (1.00, .14, -.14)
    ]
    back  = ['#221620', '#3a2636', '#583a52', '#7c5474', '#a8769e', '#d8a8cc']
    flank = ['#281a24', '#422a3c', '#62405a', '#8a5c7e', '#b880a8', '#e6b0d6']
    belly = ['#2c1e28', '#463040', '#684860', '#906886', '#be92b2', '#eac2de']
    F = Fish('purple_spotted_gudgeon', 25, 9.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=16, eye=(0.82, 0.38, 2, '#d46c38'))
    B = F.B
    # 3 oblique purple-red facial stripes behind eye
    strk = '#682044'
    F.marks += [m_stripe(B, .74, .88, [(.74, .42), (.88, .38)], 1.0, strk)]
    F.marks += [m_stripe(B, .76, .90, [(.76, .56), (.90, .50)], 1.0, strk)]
    F.marks += [m_stripe(B, .78, .92, [(.78, .70), (.92, .64)], 1.0, strk)]
    # Rows of red-orange and violet spots along flank
    for u_s in (.18, .30, .42, .54, .66):
        F.marks += [m_spot(B, u_s, .38, 0.8, '#e65c28'), m_spot(B, u_s + .06, .62, 0.8, '#a85cb0')]
    # Rounded fins with orange-red margins and violet lines
    fin_col = '#b880a8'
    d1 = dorsal(B, .52, .70, 3.4, 'round', col=fin_col, lean=0.2, n=8)
    d2 = dorsal(B, .16, .46, 3.8, 'round', col=fin_col, lean=0.2, n=12)
    a = anal(B, .14, .46, 3.4, 'round', col=fin_col, lean=0.2, n=12)
    c = caudal(B, 'round', 5.8, col=fin_col)
    pel = pelvic(B, .54, 2.6, col=fin_col)
    pec = pectoral(B, .78, .66, 3.4, col=fin_col)
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def midgleys_carp_gudgeon():
    # 11. Midgley's Carp Gudgeon: small translucent olive-tan gudgeon, faint side reticulations, rounded fins with orange-red band and white tip
    P = [
        (0.00, .36, -.34),
        (0.12, .48, -.46),
        (0.28, .80, -.78),
        (0.48, .96, -.94),
        (0.66, 1.0, -.96),
        (0.80, .90, -.86),
        (0.90, .70, -.62),
        (0.96, .42, -.34),
        (1.00, .12, -.10)
    ]
    back  = ['#222016', '#3a3626', '#56503a', '#787052', '#a69c76', '#ded4ac']
    flank = ['#28261a', '#423e2c', '#605a42', '#867e5e', '#b6ac84', '#ece2ba']
    belly = ['#2c2a1e', '#464232', '#66604a', '#8e866a', '#beb696', '#f0e8cc']
    F = Fish('midgleys_carp_gudgeon', 22, 8.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=18, eye=(0.82, 0.38, 2, '#d8ac44'))
    B = F.B
    # Faint mid-lateral smudges
    for u_sm in (.20, .34, .48, .62, .76):
        F.marks += [m_spot(B, u_sm, .50, 0.8, '#1e1c12')]
    # Fins with orange-red band and white tip
    fin_col = '#b6ac84'
    orn = '#e65c28'
    wht = '#f4f0e0'
    d1 = dorsal(B, .52, .68, 3.2, 'round', col=fin_col, lean=0.2, n=7, sig=True)
    d1['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.2, wht),
                  (lambda X, Y, B=B: (Y > B.top(np.clip(X, 0, B.L)) + 1.2) & (Y <= B.top(np.clip(X, 0, B.L)) + 2.2), orn)]
    d2 = dorsal(B, .16, .44, 3.4, 'round', col=fin_col, lean=0.2, n=10, sig=True)
    d2['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.4, wht),
                  (lambda X, Y, B=B: (Y > B.top(np.clip(X, 0, B.L)) + 1.2) & (Y <= B.top(np.clip(X, 0, B.L)) + 2.4), orn)]
    a = anal(B, .14, .44, 3.0, 'round', col=fin_col, lean=0.2, n=10, sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.0, wht),
                 (lambda X, Y, B=B: (Y < B.bot(np.clip(X, 0, B.L)) - 1.0) & (Y >= B.bot(np.clip(X, 0, B.L)) - 2.0), orn)]
    c = caudal(B, 'round', 5.2, col=fin_col)
    pel = pelvic(B, .52, 2.2, col=fin_col)
    pec = pectoral(B, .78, .64, 2.8, col=fin_col)
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def fly_specked_hardyhead():
    # 12. Fly-Specked Hardyhead: slim torpedo silvery-green body, bright silver mid-lateral band, peppered with dark fly specks, two small dorsals
    P = [
        (0.00, .26, -.24),
        (0.12, .38, -.36),
        (0.28, .68, -.66),
        (0.48, .88, -.86),
        (0.66, .92, -.88),
        (0.80, .80, -.74),
        (0.90, .56, -.48),
        (0.96, .28, -.18),
        (1.00, .08, -.06)
    ]
    back  = ['#1a241e', '#2c3a32', '#44564c', '#627a6e', '#8aa496', '#bed6ca']
    flank = ['#202c26', '#34443c', '#4c6258', '#6c887c', '#96b4a6', '#cce6d8']
    belly = ['#26322c', '#3c4e46', '#586e64', '#7c968a', '#a6c2b4', '#d8f0e2']
    F = Fish('fly_specked_hardyhead', 23, 7.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=22, eye=(0.82, 0.40, 2, '#d0e0d6'))
    B = F.B
    # Brilliant silver-white reflective mid-lateral stripe
    F.marks += [m_stripe(B, .02, .88, [(.02, .48), (.88, .46)], 1.5, '#eef6f0')]
    # Peppered dark fly specks along flanks
    d_col = '#121a16'
    for u_sp, t_sp in scatter(12, .15, .82, .22, .76, seed=0.47, gap=0.08):
        F.marks += [m_spot(B, u_sp, t_sp, 0.6, d_col)]
    # Fins: two small separate dorsals
    fin_col = '#96b4a6'
    d1 = dorsal(B, .52, .62, 2.6, 'tri', col=fin_col, lean=0.3, n=5)
    d2 = dorsal(B, .16, .38, 2.8, 'round', col=fin_col, lean=0.3, n=8)
    a = anal(B, .12, .42, 2.8, 'round', col=fin_col, lean=0.3, n=10)
    c = caudal(B, 'fork', 5.6, col=fin_col)
    pel = pelvic(B, .54, 2.0, col=fin_col)
    pec = pectoral(B, .80, .60, 2.8, col=fin_col)
    F.fins += [c, d1, d2, a, pel, pec]
    return F

SCENE = {
    'checkered_rainbowfish': dict(band=(40, 200), speed=24, fps=10, crowd=50),
    'western_rainbowfish': dict(band=(40, 200), speed=24, fps=10, crowd=50),
    'exquisite_rainbowfish': dict(band=(30, 190), speed=26, fps=10, crowd=45),
    'black_banded_rainbowfish': dict(band=(50, 210), speed=24, fps=10, crowd=50),
    'delicate_blue_eye': dict(band=(0, 90), speed=24, fps=11, crowd=35),
    'pacific_blue_eye': dict(band=(0, 100), speed=24, fps=11, crowd=40),
    'spotted_blue_eye': dict(band=(0, 110), speed=22, fps=11, crowd=40),
    'sailfin_glassfish': dict(band=(60, 210), speed=18, fps=9, crowd=45, rest=(0.8, 2.5)),
    'empire_gudgeon': dict(band=(120, 245), speed=16, fps=9, crowd=45, rest=(1.0, 3.0)),
    'purple_spotted_gudgeon': dict(band=(190, 256), speed=12, fps=8, crowd=45, rest=(1.5, 4.0)),
    'midgleys_carp_gudgeon': dict(band=(130, 245), speed=16, fps=9, crowd=40, rest=(1.0, 3.0)),
    'fly_specked_hardyhead': dict(band=(0, 120), speed=28, fps=10, crowd=40),
}
