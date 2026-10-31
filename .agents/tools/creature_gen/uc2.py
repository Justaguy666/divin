"""Underwater Cave batch 2 - medium/large swimmers, apex predators, eels, and cave brotulas.
Style v5 Cel-shading redesign: Clean cel-shading masses (PILOT_DITH=0.0), consolidated palettes,
smooth sel-out outlines, 0 A=C errors, and 0 boundary touches.
"""
import numpy as np
import swim
from swim import Fish, tooth, dorsal, anal, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from sp1 import bands, np_r
import pal; pal.use('uc')
from pal import ramp

ALL = [
    'atlantic_spadefish', 'yellowtail_snapper', 'brown_meagre', 'forkbeard',
    'dusky_grouper', 'goliath_grouper', 'atlantic_tarpon', 'nurse_shark',
    'sand_tiger_shark', 'spotted_moray', 'european_conger', 'cuban_cave_cusk_eel',
    'black_cave_brotula'
]

GROUP = [(0, .34, -.34), (.1, .48, -.46), (.3, .84, -.82), (.5, 1, -.98), (.66, 1, -.98), (.8, .9, -.92), (.9, .68, -.76), (.96, .42, -.56), (1, .14, -.36)]
EEL = [(0, .1, -.1), (.06, .5, -.5), (.2, .84, -.84), (.4, .98, -.98), (.6, 1, -1), (.8, .98, -.96), (.9, .86, -.8), (.96, .6, -.56), (1, .26, -.3)]
SHARK = [(0, .24, -.22), (.08, .42, -.36), (.22, .74, -.66), (.42, .98, -.9), (.6, 1, -.92), (.76, .9, -.86), (.88, .66, -.66), (.95, .4, -.46), (1, .14, -.3)]

# =============================================================================
# 1. ATLANTIC SPADEFISH (Chaetodipterus faber) - 50x50
# Deep, nearly circular disc silhouette, silver-grey with 4 dark vertical bars
# (first through eye), tall falcate soft dorsal and anal lobes, small mouth.
# =============================================================================
def atlantic_spadefish():
    P = [(0, .2, -.2), (.08, .4, -.4), (.2, .76, -.76), (.36, .98, -.98), (.52, 1, -1), (.66, .94, -.94), (.78, .8, -.8), (.88, .6, -.58), (.95, .38, -.34), (1, .16, -.12)]
    F = Fish('atlantic_spadefish', 34, 28, P, bands('#444c52', '#969ea4', '#d8dee2'), tilt=13, eye=(0.86, 0.40, 2, '#c8c8c2'))
    B = F.B
    F.marks += [m_bar(B, u, 2.2, .02, .98, '#181e22') for u in (.84, .62, .42, .24)]
    fin_col = '#747e86'
    F.fins += [
        caudal(B, 'emarg', 6.4, col=fin_col),
        dorsal(B, .52, .70, 3.0, 'spiny', col='#667078', lean=0.3, n=8),
        dorsal(B, .14, .50, 9.0, 'sail', col=fin_col, lean=0.8, n=12),
        anal(B, .14, .48, 8.0, 'sail', col=fin_col, lean=0.8, n=12),
        pelvic(B, .66, 4.4, col='#667078'),
        pectoral(B, .78, .56, 3.4, col='#909aa4')
    ]
    F.mouth = (.5, 1.0)
    return F

# =============================================================================
# 2. YELLOWTAIL SNAPPER (Ocyurus chrysurus) - 60x28
# Streamlined snapper, steel blue-grey back, bright canary yellow mid-lateral
# stripe widening into deeply forked all-yellow tail, yellow upper flank spots.
# =============================================================================
def yellowtail_snapper():
    P = [(0, .26, -.26), (.1, .4, -.38), (.28, .8, -.76), (.46, .98, -.94), (.62, 1, -.96), (.76, .9, -.88), (.88, .66, -.64), (.95, .4, -.42), (1, .14, -.24)]
    F = Fish('yellowtail_snapper', 44, 13, P, bands('#364064', '#8692b6', '#e0e4ee'), tilt=12, eye=(0.86, 0.38, 2, '#eec028'))
    B = F.B
    rng = np.random.RandomState(31)
    yel = '#f2c424'
    F.marks += [m_stripe(B, .0, 1.0, [(0, .46), (.6, .44), (1, .5)], 1.6, yel)]
    F.marks += [m_spot(B, u, t, .45, yel) for u, t in zip(rng.uniform(.1, .8, 12), rng.uniform(.1, .32, 12))]
    fin_yel = '#d8b434'
    F.fins += [
        caudal(B, 'deepfork', 10.0, col=yel, sig=True),
        dorsal(B, .42, .68, 3.8, 'spiny', col=fin_yel, lean=0.3, n=10),
        dorsal(B, .18, .42, 3.4, 'tri', col=fin_yel, lean=0.5, n=7),
        anal(B, .16, .32, 3.2, 'tri', col=fin_yel, n=6),
        pelvic(B, .6, 3.2, col='#ded49e'),
        pectoral(B, .78, .58, 3.8, col='#c8ccd4')
    ]
    F.gill = (.78, .22, .85, 1.4)
    F.mouth = (.56, 2.0)
    return F

# =============================================================================
# 3. BROWN MEAGRE (Sciaena umbra) - 58x30
# Humpbacked croaker, dark bronze-brown with rich golden reflections, dotted
# scale dashes, jet-black pelvics and anal with contrasting bright white margin.
# =============================================================================
def brown_meagre():
    P = [(0, .3, -.3), (.1, .46, -.42), (.3, .86, -.76), (.5, 1, -.92), (.66, 1, -.92), (.8, .9, -.86), (.9, .7, -.7), (.96, .46, -.5), (1, .2, -.34)]
    F = Fish('brown_meagre', 44, 15, P, bands('#3a2c1a', '#7a5a36', '#b8945c'), tilt=12, eye=(0.86, 0.4, 2, '#c89848'))
    B = F.B
    F.marks += [m_dash(B, .06, .82, t, .7, -1, 2.0, 1.0, off=k * 1.0) for k, t in enumerate((.3, .46, .62))]
    white_edge = '#f4f0e6'
    pel = pelvic(B, .62, 4.4, col='#14100c')
    pel['band'] = [(lambda X, Y, x0=.62 * B.L: X > x0 + 0.4, white_edge)]
    an = anal(B, .14, .3, 4.2, 'round', col='#14100c', n=7)
    an['band'] = [(lambda X, Y, x0=.3 * B.L: X > x0 - 1.0, white_edge)]
    fin_bronze = '#584028'
    F.fins += [
        caudal(B, 'truncate', 7.0, col=fin_bronze),
        dorsal(B, .56, .76, 5.0, 'spiny', col='#4c3620', lean=0.3, n=9),
        dorsal(B, .12, .56, 4.0, 'round', col=fin_bronze, n=14),
        an, pel,
        pectoral(B, .78, .56, 4.2, col='#7a5c38')
    ]
    F.gill = (.8, .2, .85, 1.5)
    F.mouth = (.7, 1.6)
    return F

# =============================================================================
# 4. FORKBEARD (Phycis phycis) - 54x24
# Brown cod-like body, two dorsals, long anal, chin barbel, pelvics modified
# into long bifurcated trailing filaments, dark spot at pectoral base.
# =============================================================================
def forkbeard():
    P = [(0, .26, -.26), (.1, .4, -.38), (.28, .78, -.74), (.46, .98, -.94), (.62, 1, -.98), (.76, .94, -.92), (.88, .72, -.74), (.95, .44, -.5), (1, .16, -.32)]
    F = Fish('forkbeard', 44, 11.4, P, bands('#462e1e', '#886044', '#c8ab92'), tilt=11, eye=(0.86, 0.38, 2, '#c49c68'))
    B = F.B
    F.marks += [m_spot(B, .74, .52, .9, '#1a100c')]
    fin_col = '#74523a'
    F.fins += [
        caudal(B, 'round', 5.6, col=fin_col),
        dorsal(B, .62, .72, 3.8, 'tri', col='#684630', lean=0.4, n=5),
        dorsal(B, .06, .6, 2.8, 'flat', col=fin_col, n=22, lean=0.1),
        anal(B, .06, .5, 2.4, 'flat', col=fin_col, n=18, lean=0.1),
        pectoral(B, .78, .56, 3.6, col='#926e52'),
        barbel(B, .7, 1.0, 7.0, -150, '#baa084', thick=0.45),
        barbel(B, .68, 1.0, 6.0, -158, '#ac9074', thick=0.45),
        barbel(B, .95, .96, 2.0, -80, '#baa084')
    ]
    F.gill = (.8, .2, .85, 1.4)
    F.mouth = (.6, 1.8)
    return F

# =============================================================================
# 5. DUSKY GROUPER (Epinephelus marginatus) - 72x34
# Heavy dark reddish-brown grouper, mottled pale blotches in irregular rows,
# big jaw, distinct white edges on rounded tail, soft dorsal, and anal.
# =============================================================================
def dusky_grouper():
    F = Fish('dusky_grouper', 58, 18, GROUP, bands('#3c2018', '#6a3c2a', '#b08654'), tilt=11, eye=(0.86, 0.36, 2, '#c48844'))
    B = F.B
    rng = np.random.RandomState(32)
    F.marks += [m_spot(B, u, t, 1.3 + .6 * rng.rand(), '#c4a080') for u, t in zip(rng.uniform(.1, .84, 20), rng.uniform(.12, .62, 20))]
    white_edge = '#f0e6d6'
    edge = [(lambda X, Y, B=B: (Y > B.top(np.clip(X, 0, B.L)) + 3.4) | (Y < B.bot(np.clip(X, 0, B.L)) - 3.2) | (X < -5.2), white_edge)]
    tail = caudal(B, 'round', 9.0, col='#5a3022')
    tail['band'] = edge
    d2 = dorsal(B, .16, .44, 5.0, 'round', col='#5a3022', n=9)
    d2['band'] = edge
    an = anal(B, .14, .32, 4.6, 'round', col='#5a3022', n=8)
    an['band'] = edge
    F.fins += [
        tail,
        dorsal(B, .44, .76, 4.0, 'spiny', col='#50281c', lean=0.2, n=11),
        d2, an,
        pelvic(B, .64, 4.4, col='#6a3c2a'),
        pectoral(B, .78, .58, 5.2, col='#7c4832')
    ]
    F.gill = (.78, .2, .85, 1.7)
    F.mouth = (.62, 4.6)
    return F

# =============================================================================
# 6. GOLIATH GROUPER (Epinephelus itajara) - 110x48
# Enormous titan grouper, broad flat head, tiny eyes, tawny olive-brown with
# dark oblique bands and fine stippling on head and fin bases.
# =============================================================================
def goliath_grouper():
    F = Fish('goliath_grouper', 92, 30, GROUP, bands('#3c341a', '#746438', '#b09e6c'), tilt=8, eye=(0.88, 0.34, 2, '#b0904a'))
    B = F.B
    rng = np.random.RandomState(33)
    F.marks += [m_bar(B, u, 4.0, .04, .84, '#241e0e', lean=0.6) for u in np_r(.1, .74, 6)]
    F.marks += [m_spot(B, u, t, .5, '#161208') for u, t in zip(rng.uniform(.78, .98, 18), rng.uniform(.1, .8, 18))]
    dots = [(lambda X, Y: (np.round(X * .6) + np.round(Y * .6)) % 4 == 0, '#241e0e')]
    fin_col = '#645630'
    tail = caudal(B, 'round', 14.0, col=fin_col)
    tail['band'] = dots
    d2 = dorsal(B, .16, .44, 7.0, 'round', col=fin_col, n=9)
    d2['band'] = dots
    an = anal(B, .14, .32, 6.6, 'round', col=fin_col, n=8)
    an['band'] = dots
    F.fins += [
        tail,
        dorsal(B, .44, .76, 5.4, 'spiny', col='#584a28', lean=0.2, n=11),
        d2, an,
        pelvic(B, .64, 6.4, col='#726438'),
        pectoral(B, .78, .58, 8.0, col='#847444')
    ]
    F.gill = (.8, .2, .85, 2.2)
    F.mouth = (.62, 7.0)
    return F

# =============================================================================
# 7. ATLANTIC TARPON (Megalops atlanticus) - 106x40
# Giant silver king, bright silver-chrome with shiny dark-edged scales, steel
# blue back, upturned bony jaw, long filament trailing from dorsal fin.
# =============================================================================
def atlantic_tarpon():
    P = [(0, .28, -.28), (.1, .42, -.4), (.28, .8, -.8), (.46, 1, -.98), (.62, 1, -.98), (.76, .9, -.88), (.88, .64, -.66), (.95, .4, -.46), (1, .2, -.32)]
    F = Fish('atlantic_tarpon', 84, 22, P, bands('#2e3a48', '#9ca8b4', '#e2e8ee'), tilt=9, eye=(0.86, 0.42, 3, '#ccd4dc'))
    B = F.B
    F.marks += [m_dash(B, .06, .84, t, .9, '#222a32', 3.4, 1.2, off=k * 1.7) for k, t in enumerate((.22, .36, .5, .64, .78))]
    fin_col = '#74808c'
    F.fins += [
        caudal(B, 'deepfork', 15.0, col=fin_col),
        dorsal(B, .44, .56, 6.0, 'tri', col=fin_col, lean=0.4, n=7),
        barbel(B, .45, 0, 12.0, 160, '#68727e'),
        anal(B, .12, .3, 4.6, 'tri', col='#8894a0', n=8),
        pelvic(B, .5, 4.6, col='#9eaab4'),
        pectoral(B, .8, .7, 5.6, col='#b0bac4')
    ]
    F.gill = (.8, .2, .85, 2.0)
    F.mouth = (.2, 5.0)
    return F

# =============================================================================
# 8. NURSE SHARK (Ginglymostoma cirratum) - 108x32
# Benthic caramel-tan shark, two rounded dorsals set far back and nearly equal,
# nasal barbels at nostrils, small eyes, long upper tail lobe.
# =============================================================================
def nurse_shark():
    P = [(0, .3, -.3), (.08, .46, -.46), (.22, .76, -.76), (.42, .98, -.96), (.6, 1, -.98), (.76, .94, -.94), (.88, .76, -.8), (.95, .52, -.62), (1, .3, -.46)]
    F = Fish('nurse_shark', 88, 14, P, bands('#503c22', '#8c7042', '#c2a472'), tilt=7, eye=(0.88, 0.34, 1, '#b89454'))
    B = F.B
    fin_col = '#745c34'
    F.fins += [
        caudal(B, 'hetero', 14.0, col=fin_col, upper=1.4, lower=0.25),
        dorsal(B, .42, .52, 5.4, 'round', col='#6a522e', lean=0.4, n=7),
        dorsal(B, .28, .38, 4.6, 'round', col='#6a522e', lean=0.4, n=6),
        anal(B, .2, .3, 3.4, 'round', col=fin_col, n=6),
        pelvic(B, .38, 3.6, col=fin_col),
        pectoral(B, .74, .8, 7.0, ang=30, width=0.45, col=fin_col),
        barbel(B, .99, .7, 2.4, -70, '#bca070', thick=0.55)
    ]
    F.mouth = (.8, 2.0)
    return F

# =============================================================================
# 9. SAND TIGER SHARK (Carcharias taurus) - 116x34
# Heavy grey-brown apex shark with rusty-brown spots, pointed snout, needle
# teeth protruding outside mouth, two large equal dorsals set well back.
# =============================================================================
def sand_tiger_shark():
    F = Fish('sand_tiger_shark', 96, 15, SHARK, bands('#504a40', '#8c8474', '#c8c4b6'), tilt=7, eye=(0.88, 0.38, 2, '#b8aa84'))
    B = F.B
    rng = np.random.RandomState(34)
    F.marks += [m_spot(B, u, t, .8 + .4 * rng.rand(), '#643422') for u, t in zip(rng.uniform(.1, .7, 22), rng.uniform(.2, .66, 22))]
    fin_col = '#746e62'
    F.fins += [
        caudal(B, 'hetero', 15.0, col=fin_col, upper=1.35, lower=0.6),
        dorsal(B, .5, .62, 7.0, 'tri', col='#6a6458', lean=0.6, n=7),
        dorsal(B, .3, .42, 6.4, 'tri', col='#6a6458', lean=0.6, n=7),
        anal(B, .24, .34, 4.6, 'tri', col=fin_col, n=6),
        pelvic(B, .4, 4.6, col=fin_col),
        pectoral(B, .72, .8, 9.0, ang=35, width=0.4, col=fin_col),
        tooth(B, .95, 1.0, ln=0.4, gap=0.0, col='#f0ece4'),
        tooth(B, .97, 1.0, ln=0.4, gap=0.0, col='#f0ece4')
    ]
    F.mouth = (.84, 4.0)
    return F

# =============================================================================
# 10. SPOTTED MORAY (Gymnothorax moringa) - 76x24
# Moray eel, pale cream-gold ground densely covered in dark chocolate-black
# leopard blotches, continuous dorsal starting on head, gaping mouth.
# =============================================================================
def spotted_moray():
    F = Fish('spotted_moray', 70, 9.4, EEL, bands('#a49454', '#d0c28a', '#e8e0b6'), tilt=7, eye=(0.92, 0.36, 2, '#d4c464'))
    B = F.B
    rng = np.random.RandomState(35)
    F.marks += [m_spot(B, u, t, .7 + .6 * rng.rand(), '#22180e') for u, t in zip(rng.uniform(.02, .98, 60), rng.uniform(.06, .94, 60))]
    spots = [(lambda X, Y: (np.round(X * .8) * 2 + np.round(Y * .8)) % 3 == 0, '#22180e')]
    df = dorsal(B, .0, .9, 2.4, 'flat', col='#b0a06c', n=34, lean=0.0)
    df['band'] = spots
    af = anal(B, .0, .5, 2.2, 'flat', col='#b0a06c', n=20, lean=0.0)
    af['band'] = spots
    F.fins += [df, af, caudal(B, 'round', 3.0, col='#b0a06c')]
    F.mouth = (.56, 3.0)
    return F

# =============================================================================
# 11. EUROPEAN CONGER (Conger conger) - 86x24
# Big scaleless eel, slate grey-blue above, pale grey below, dorsal edged with
# a bold black border, prominent snout, pointed pectoral fins.
# =============================================================================
def european_conger():
    F = Fish('european_conger', 80, 10, EEL, bands('#2e3640', '#626e7a', '#b4bcc2'), tilt=7, eye=(0.92, 0.36, 2, '#b8b8b0'))
    B = F.B
    black = [(lambda X, Y, B=B: (Y > B.top(np.clip(X, 0, B.L)) + 1.6) | (Y < B.bot(np.clip(X, 0, B.L)) - 1.4), '#0e1218')]
    df = dorsal(B, .0, .74, 2.4, 'flat', col='#4c5662', n=30, lean=0.0)
    df['band'] = black
    af = anal(B, .0, .5, 2.2, 'flat', col='#56606c', n=20, lean=0.0)
    af['band'] = black
    F.fins += [
        df, af,
        caudal(B, 'round', 3.0, col='#4c5662'),
        pectoral(B, .82, .6, 3.6, width=0.4, col='#76828a')
    ]
    F.mouth = (.6, 3.0)
    return F

# =============================================================================
# 12. CUBAN CAVE CUSK EEL (Lucifuga dentata) - 48x20
# Blind troglobite, translucent pinkish-violet, eel-like body tapering to pointed
# tail joined to dorsal and anal, thread-like pelvic barbels under throat.
# =============================================================================
def cuban_cave_cusk_eel():
    P = [(0, .1, -.1), (.08, .4, -.4), (.24, .74, -.74), (.44, .94, -.94), (.62, 1, -1), (.78, 1, -1), (.88, .9, -.92), (.95, .66, -.72), (1, .34, -.46)]
    F = Fish('cuban_cave_cusk_eel', 40, 8.4, P, bands('#76545c', '#b0888e', '#dec4c2'), tilt=10, eye=None)
    B = F.B
    F.marks += [m_spot(B, .9, .36, .6, '#a47880')]
    fin_col = '#a88288'
    F.fins += [
        dorsal(B, .0, .62, 2.2, 'flat', col=fin_col, n=22, lean=0.0),
        anal(B, .0, .5, 2.0, 'flat', col=fin_col, n=18, lean=0.0),
        caudal(B, 'lance', 3.0, col=fin_col),
        pectoral(B, .82, .6, 2.8, col='#c09fa4'),
        barbel(B, .86, 1.0, 3.0, -150, '#caa8ac', thick=0.45)
    ]
    F.mouth = (.6, 1.6)
    return F

# =============================================================================
# 13. BLACK CAVE BROTULA (Stygnobrotula latebricola) - 52x22
# Velvety dark espresso-black fish of cave crevices, small eyes, long dorsal
# and anal confluent with paddle tail, thread-like pelvics, snout barbels.
# =============================================================================
def black_cave_brotula():
    P = [(0, .14, -.14), (.08, .44, -.44), (.24, .78, -.78), (.44, .96, -.96), (.62, 1, -1), (.78, 1, -.98), (.88, .88, -.88), (.95, .64, -.66), (1, .3, -.4)]
    F = Fish('black_cave_brotula', 44, 9.0, P, bands('#2e2826', '#4e4642', '#766c66'), tilt=10, eye=(0.9, 0.36, 1, '#828274'))
    B = F.B
    fin_col = '#46403c'
    F.fins += [
        dorsal(B, .0, .66, 2.4, 'flat', col=fin_col, n=24, lean=0.0),
        anal(B, .0, .52, 2.2, 'flat', col=fin_col, n=20, lean=0.0),
        caudal(B, 'round', 3.2, col=fin_col),
        pectoral(B, .82, .6, 3.0, col='#504844'),
        barbel(B, .86, 1.0, 3.4, -150, '#746c64', thick=0.45),
        barbel(B, .99, .7, 1.2, -60, '#746c64')
    ]
    F.mouth = (.6, 1.4)
    return F

SCENE = {
    'atlantic_spadefish': dict(band=(40, 200), speed=14, fps=8, crowd=80),
    'yellowtail_snapper': dict(band=(40, 210), speed=24, fps=8, crowd=80),
    'brown_meagre': dict(band=(120, 245), speed=12, fps=8, crowd=85, rest=(1.5, 4.0)),
    'forkbeard': dict(band=(170, 250), speed=12, fps=8, crowd=85, rest=(1.5, 4.0)),
    'dusky_grouper': dict(band=(130, 250), speed=12, fps=7, crowd=110, rest=(2.0, 5.0)),
    'goliath_grouper': dict(band=(150, 250), speed=8, fps=6, crowd=170, rest=(3.0, 7.0)),
    'atlantic_tarpon': dict(band=(20, 200), speed=20, fps=7, crowd=150, rest=(1.0, 3.0)),
    'nurse_shark': dict(band=(210, 258), speed=10, fps=6, crowd=150, rest=(3.0, 7.0)),
    'sand_tiger_shark': dict(band=(60, 230), speed=14, fps=6, crowd=160, rest=(1.0, 3.0)),
    'spotted_moray': dict(band=(200, 258), speed=8, fps=6, crowd=110, rest=(2.0, 6.0)),
    'european_conger': dict(band=(200, 258), speed=10, fps=6, crowd=120, rest=(2.0, 6.0)),
    'cuban_cave_cusk_eel': dict(band=(190, 258), speed=8, fps=7, crowd=70, rest=(1.5, 4.0)),
    'black_cave_brotula': dict(band=(190, 258), speed=8, fps=7, crowd=70, rest=(1.5, 4.0)),
}
