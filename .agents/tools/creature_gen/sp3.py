"""Clear Spring batch 3 - large swimmers, each defined from its species name.
Redesigned with unique silhouettes, dedicated palettes and clean cel-shading.
"""
import numpy as np
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from pal import ramp, FAM, fc
from v3h import m_hline, scatter, fin_spots, trail
from sp1 import bands, np_r

ALL = ['curimbata', 'piraputanga', 'piracanjuba', 'golden_dorado', 'common_snook',
       'florida_gar', 'pacu', 'pintado', 'gulf_sturgeon']

def curimbata():
    # 1. Curimbata: high-backed silver migratory fish, fleshy sucker lips, zigzag banded tail, dark-tipped dorsal
    P = [(0, .34, -.34), (.10, .50, -.46), (.28, .90, -.80), (.46, 1.0, -.96), (.62, .98, -.96), (.76, .84, -.84), (.88, .58, -.58), (.96, .30, -.32), (1, .10, -.16)]
    back  = ['#1c2e38', '#304858', '#4c6c80', '#7296ac', '#aed0e4', '#e2f0f8']
    flank = ['#223642', '#385464', '#587c92', '#82acc4', '#bee0f2', '#ecf6fc']
    belly = ['#2a404c', '#426070', '#668e9e', '#94bcc8', '#d0eaf4', '#f4fafc']
    F = Fish('curimbata', 40, 17.0, P, [(0.34, 0.38, back), (0.86, 0.86, flank), (1.01, 1.01, belly)], tilt=12, eye=(0.86, 0.40, 3, '#d8d4a8'))
    B = F.B
    F.marks += [m_spot(B, .995, .58, 1.2, '#f0d8c4', aspect=0.8)]
    F.marks += [m_hline(B, .10, .80, y, 1.0, '#263c48') for y in (2.4, -1.6)]
    tail = caudal(B, 'fork', 10.0, col='#82acc4')
    tail['band'] = [(lambda X, Y: (X < -2.2) & (((-X + 0.6 * np.abs(Y - 0.0)) % 4.6) < 1.8), '#142028')]
    dor = dorsal(B, .44, .60, 8.0, 'tri', col='#82acc4', lean=0.5, n=10)
    dor['band'] = [(lambda X, Y, B=B: Y > B.top(X) + 5.4, '#1c2e38')]
    F.fins += [tail, dor, adipose(B, .14, 2.6, 2.0, col='#4c6c80'),
               anal(B, .14, .28, 4.6, 'tri', col='#d0eaf4'),
               pelvic(B, .50, 4.4, col='#d0eaf4'),
               pectoral(B, .78, .64, 4.6, col='#bee0f2')]
    return F

def piraputanga():
    # 2. Piraputanga: athletic silver Brycon, blazing red tail with bold black central streak, red adipose, humeral spot
    P = [(0, .34, -.34), (.10, .46, -.44), (.30, .84, -.80), (.48, 1.0, -.96), (.64, 1.0, -.96), (.78, .88, -.84), (.90, .60, -.56), (.97, .30, -.28), (1, .08, -.10)]
    back  = ['#1c2c36', '#2e4654', '#486a7c', '#6e96ac', '#aecadc', '#e4eff6']
    flank = ['#203440', '#365262', '#527a90', '#7aa8c2', '#bedcee', '#ecf6fc']
    belly = ['#283e4a', '#406070', '#608c9e', '#8eb8cc', '#d2e8f4', '#f6faff']
    F = Fish('piraputanga', 40, 12.6, P, [(0.34, 0.38, back), (0.86, 0.86, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.86, 0.40, 3, '#e0d8b4'))
    B = F.B; red = '#e03828'
    F.marks += [m_stripe(B, 0, .22, .50, 1.6, '#10161a'),
                m_spot(B, .74, .36, 1.5, '#18242c', aspect=1.3)]
    tail = caudal(B, 'fork', 10.4, col=red, sig=True)
    tail['band'] = [(lambda X, Y, B=B: abs(Y - (B.top(0) + B.bot(0)) / 2) < 0.9, '#10161a')]
    an = anal(B, .12, .30, 4.2, 'tri', col='#7aa8c2')
    an['band'] = [(lambda X, Y, B=B: Y < B.bot(X) - 2.6, '#f09a28')]
    F.fins += [tail, dorsal(B, .44, .56, 5.8, 'tri', col='#6e96ac', lean=0.5),
               adipose(B, .14, 2.2, 2.0, col=red, sig=True), an,
               pelvic(B, .50, 3.6, col='#bedcee'), pectoral(B, .78, .66, 4.4, col='#bedcee')]
    return F

def piracanjuba():
    # 3. Piracanjuba: deep stout Brycon, sea-green back with dark specks, large humeral blotch, BOTH tail and anal blazing red
    P = [(0, .36, -.36), (.10, .50, -.46), (.28, .88, -.80), (.46, 1.0, -.96), (.62, 1.0, -.96), (.76, .88, -.84), (.88, .60, -.56), (.96, .30, -.28), (1, .08, -.10)]
    F = Fish('piracanjuba', 44, 16.0, P, [(0.36, 0.40, back), (0.86, 0.86, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.86, 0.40, 3, '#d8d098'))
    B = F.B; red = '#d83020'
    F.marks += [m_spot(B, u, t, 0.85, '#102418') for u, t in scatter(10, .20, .76, .14, .32, seed=0.45, gap=0.07)]
    F.marks += [m_spot(B, .76, .42, 2.2, '#102016', aspect=1.3),
                m_stripe(B, 0, .16, .50, 1.6, '#0c1610')]
    tail = caudal(B, 'fork', 11.0, col=red, sig=True)
    tail['band'] = [(lambda X, Y, B=B: abs(Y - (B.top(0) + B.bot(0)) / 2) < 0.9, '#0c1610')]
    F.fins += [tail, dorsal(B, .44, .58, 6.4, 'tri', col='#68aa86', lean=0.5),
               adipose(B, .14, 2.6, 2.2, col='#427e60'),
               anal(B, .12, .32, 4.8, 'tri', col=red, sig=True),
               pelvic(B, .50, 4.0, col='#e46444', sig=True),
               pectoral(B, .78, .66, 4.6, col='#b4e4cc')]
    return F

def golden_dorado():
    # 4. Golden Dorado: magnificent muscular golden king of clear springs, brilliant yellow-gold, staggered dash scale lines, red-orange tail
    P = [(0, .36, -.36), (.10, .48, -.46), (.30, .86, -.82), (.48, 1.0, -.96), (.64, 1.0, -.96), (.78, .90, -.86), (.90, .64, -.62), (.97, .34, -.42), (1, .12, -.26)]
    back  = ['#4c2e04', '#804e06', '#ba7a10', '#e4a620', '#ffd048', '#fff0a0']
    flank = ['#583606', '#905a08', '#cc8a14', '#f0b426', '#ffdc60', '#fff4b8']
    belly = ['#64400a', '#a26a10', '#de9e22', '#fac442', '#ffe684', '#fff8d0']
    F = Fish('golden_dorado', 46, 15.0, P, [(0.34, 0.38, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.86, 0.40, 3, '#f0c040'))
    B = F.B; dk = '#5a3000'
    for k, y in enumerate((3.6, 1.2, -1.2)):
        def f(x, yy, uu, tt, y=y, k=k): return (uu > .12) & (uu < .84) & (np.abs(yy - y) <= 0.5) & (((x + 2.0 * k) % 4.2) < 2.0)
        F.marks.append((f, dk))
    F.marks += [m_stripe(B, 0, .10, .50, 1.8, '#1c1208')]
    tail = caudal(B, 'fork', 12.0, col='#ea5a2a', sig=True)
    tail['band'] = [(lambda X, Y, B=B: (abs(Y - (B.top(0) + B.bot(0)) / 2) < 1.0) & (X > -7), '#1c1208')]
    F.fins += [tail, dorsal(B, .44, .58, 6.4, 'tri', col='#f0b426', sig=True, lean=0.5),
               adipose(B, .14, 2.6, 2.2, col='#ea5a2a', sig=True),
               anal(B, .12, .32, 4.6, 'tri', col='#f09a34', sig=True),
               pelvic(B, .50, 4.0, col='#f0b426', sig=True),
               pectoral(B, .78, .64, 5.0, col='#ffe684', sig=True)]
    return F

def common_snook():
    # 5. Common Snook: elongated concave-forehead predator, protruding jaw, razor-sharp black lateral line, amber pelvics & tail
    P = [(0, .34, -.34), (.10, .44, -.42), (.30, .80, -.80), (.50, 1.0, -.96), (.66, .98, -.96), (.78, .84, -.88), (.88, .58, -.70), (.96, .30, -.50), (1, .10, -.36)]
    back  = ['#362616', '#563e26', '#7e5c3c', '#aa8258', '#d4b28c', '#f2e4d2']
    flank = ['#263640', '#3c5260', '#5a788c', '#84a6bc', '#c0d8e8', '#ecf4fa']
    belly = ['#30424c', '#48606e', '#6a8a9a', '#96b8c8', '#d2e8f4', '#f6fafc']
    F = Fish('common_snook', 48, 13.0, P, [(0.36, 0.40, back), (0.86, 0.86, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.86, 0.36, 3, '#d8c890'))
    B = F.B
    F.marks += [m_stripe(B, 0, .80, [(0, .50), (.40, .46), (.80, .36)], 1.5, '#0c1012')]
    tail = caudal(B, 'fork', 10.4, col='#e49e28', sig=True)
    tail['band'] = [(lambda X, Y, B=B: abs(Y - (B.top(0) + B.bot(0)) / 2) < 0.7, '#1c1e20')]
    F.fins += [tail, dorsal(B, .48, .64, 6.8, 'spiny', col='#aa8258', lean=0.3, n=9),
               dorsal(B, .24, .38, 5.4, 'tri', col='#84a6bc', lean=0.4, n=8),
               anal(B, .20, .32, 4.8, 'tri', col='#c0d8e8'),
               pelvic(B, .56, 4.4, col='#f0a830', sig=True),
               pectoral(B, .78, .56, 4.6, col='#c0d8e8')]
    return F

def florida_gar():
    # 6. Florida Gar: cylindrical armored tube, duckbill snout, covered in bold round dark spots across body and fins, posterior fins
    P = [(0, .50, -.50), (.08, .74, -.72), (.20, .92, -.90), (.40, 1.0, -1.0), (.56, 1.0, -.98), (.66, .94, -.90), (.73, .80, -.74), (.79, .62, -.56), (.88, .50, -.46), (1, .34, -.30)]
    back  = ['#1e3020', '#304c34', '#4c7250', '#729e78', '#aed0b4', '#e2f2e6']
    flank = ['#2c3222', '#465038', '#6a7656', '#96a47e', '#ccdac0', '#eff4ec']
    belly = ['#36382a', '#525642', '#787e64', '#a6ae90', '#d8dec8', '#f4f6f0']
    F = Fish('florida_gar', 50, 9.4, P, [(0.38, 0.42, back), (0.80, 0.80, flank), (1.01, 1.01, belly)], tilt=8, eye=(0.75, 0.36, 2, '#d8a83a'))
    B = F.B; sp = '#0e1a12'
    F.marks += [m_spot(B, u, t, 1.1, sp) for u, t in scatter(16, .04, .72, .16, .72, seed=0.33, gap=0.07)]
    F.marks += [m_spot(B, u, t, 0.95, sp) for u, t in ((.80, .32), (.88, .50), (.94, .36))]
    tail = caudal(B, 'round', 8.2, col='#729e78')
    tail['band'] = [fin_spots([(-2.4, .4), (-4.6, 2.2), (-4.8, -1.8), (-6.4, .4), (-2.8, -2.6), (-3.0, 3.0)], 0.75, '#0e1a12')]
    df = dorsal(B, .06, .16, 4.8, 'round', col='#729e78', n=7)
    af = anal(B, .04, .15, 4.6, 'round', col='#96a47e', n=7)
    df['band'] = [fin_spots([(4.5, B.top(4.5) + 2.0), (6.8, B.top(6.8) + 1.6)], 0.75, '#0e1a12')]
    af['band'] = [fin_spots([(4.0, B.bot(4.0) - 2.0)], 0.75, '#0e1a12')]
    F.fins += [tail, df, af, pelvic(B, .40, 3.6, col='#ccdac0'), pectoral(B, .70, .78, 3.6, col='#ccdac0')]
    return F

def pacu():
    # 7. Pacu: massive deep slate disc, fiery red-orange throat and belly, orange-rimmed anal, blunt vegetarian jaw
    P = [(0, .30, -.30), (.08, .44, -.42), (.22, .80, -.80), (.40, 1.0, -.98), (.56, 1.0, -1.0), (.70, .92, -.92), (.82, .74, -.72), (.92, .46, -.42), (.98, .20, -.22), (1, .04, -.12)]
    back  = ['#1a2630', '#2c3c4a', '#465c6e', '#6c869c', '#a6bed2', '#dce8f4']
    flank = ['#20303c', '#344858', '#506c80', '#7898b0', '#b2cee2', '#e4f0fa']
    belly = ['#283a48', '#3e5466', '#5e7c92', '#8aaabf', '#c4dcf0', '#ecf4fc']
    F = Fish('pacu', 40, 26.0, P, [(0.40, 0.44, back), (0.90, 0.90, flank), (1.01, 1.01, belly)], tilt=12, eye=(0.82, 0.40, 3, '#c8b88a'))
    B = F.B
    orange_ramp = ['#4c1404', '#802608', '#b83e10', '#e85c18', '#ffa266', '#ffdfcc']
    F.patches.append((lambda X, Y, U, T: (T > .68) & (U > .20), orange_ramp))
    F.fins += [caudal(B, 'emarg', 10.2, col='#506c80'),
               dorsal(B, .44, .58, 7.6, 'tri', col='#506c80', lean=0.6, n=10),
               adipose(B, .12, 2.6, 2.2, col='#465c6e'),
               anal(B, .10, .40, 6.2, 'long', col='#e85c18', sig=True, lean=0.4, n=14),
               pelvic(B, .50, 4.6, col='#e85c18', sig=True),
               pectoral(B, .76, .60, 5.4, col='#7898b0')]
    return F

def pintado():
    # 8. Pintado (Pseudoplatystoma corruscans): giant shovel-nosed spotted sorubim,
    # very long barbels, gleaming silver-grey flank with dense dark circular spots (no vertical bars), spotted fins
    P = [(0, .34, -.34), (.10, .46, -.42), (.30, .84, -.80), (.50, 1.0, -.96), (.66, .98, -.96), (.80, .80, -.86), (.90, .52, -.66), (.97, .26, -.42), (1, .12, -.30)]
    back  = ['#1c2830', '#2e404c', '#486274', '#6e8ea4', '#a8c4d8', '#deecf6']
    flank = ['#22323c', '#384c5a', '#567284', '#80a2b8', '#bed6e8', '#edf4fa']
    belly = ['#2c3c46', '#445a66', '#688492', '#96b2c0', '#d2e4ee', '#f6fafc']
    F = Fish('pintado', 56, 13.0, P, [(0.36, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=8, eye=(0.88, 0.30, 2, '#c8c0a0'))
    B = F.B; d = '#10161a'
    # Dense staggered circular spotted pattern of Pseudoplatystoma corruscans
    for u in np.linspace(0.12, 0.78, 11):
        F.marks.append(m_spot(B, u, 0.18 + 0.08 * np.sin(u * 15), 1.0, d))
    for u in np.linspace(0.16, 0.82, 10):
        F.marks.append(m_spot(B, u, 0.40 + 0.06 * np.cos(u * 12), 1.15, d))
    for u in np.linspace(0.22, 0.76, 8):
        F.marks.append(m_spot(B, u, 0.60 + 0.05 * np.sin(u * 9), 0.9, d))
    tail = caudal(B, 'fork', 10.4, col='#80a2b8')
    tail['band'] = [fin_spots([(-3.0, 2.0), (-5.6, 3.8), (-3.2, -2.2), (-6.0, -3.6), (-7.6, .6)], 0.85, '#10161a')]
    F.fins += [tail, dorsal(B, .52, .64, 6.2, 'tri', col='#486274', lean=0.4),
               adipose(B, .20, 5.0, 2.2, col='#486274'),
               anal(B, .14, .30, 4.4, 'round', col='#80a2b8'),
               pelvic(B, .48, 4.0, col='#bed6e8'),
               pectoral(B, .82, .60, 5.0, col='#80a2b8'),
               barbel(B, .99, .55, 15, -6, '#d8e4ee'),
               barbel(B, .97, .82, 6, -60, '#c6d4de'),
               barbel(B, .95, .90, 5, -80, '#c6d4de')]
    return F

def gulf_sturgeon():
    # 9. Gulf Sturgeon: ancient armored sturgeon, upturned shovel snout with 4 barbels, 3 rows of prominent white bony scutes, shark tail
    P = [(0, .26, -.24), (.08, .44, -.40), (.20, .76, -.70), (.40, 1.0, -.92), (.60, .98, -.90), (.72, .86, -.78), (.82, .62, -.56), (.90, .40, -.38), (.97, .20, -.22), (1, .08, -.14)]
    back  = ['#202428', '#343c44', '#525e6a', '#788694', '#b0bcc8', '#e4ecf2']
    flank = ['#342c20', '#524634', '#78684e', '#a49272', '#d2c4aa', '#f2ece0']
    belly = ['#3c3830', '#5c564c', '#847e72', '#b2aca2', '#dedad2', '#f6f4f0']
    F = Fish('gulf_sturgeon', 60, 12.0, P, [(0.36, 0.40, back), (0.82, 0.82, flank), (1.01, 1.01, belly)], tilt=8, eye=(0.82, 0.34, 2, '#c4b494'))
    B = F.B; sc = '#f6f4ea'
    F.marks += [m_dash(B, .06, .78, t, 1.3, sc, 4.0, 1.6, off=k * 2) for k, t in ((0, .05), (1, .42), (0, .80))]
    tail = caudal(B, 'hetero', 12.0, col='#788694', upper=1.35, lower=0.65)
    F.fins += [tail, dorsal(B, .10, .20, 4.4, 'tri', col='#788694', lean=0.5, n=7),
               anal(B, .08, .16, 3.4, 'tri', col='#a49272', n=6),
               pelvic(B, .28, 3.4, col='#a49272'),
               pectoral(B, .74, .70, 5.8, ang=-28, width=0.45, col='#a49272'),
               barbel(B, .93, .90, 3.2, -95, '#dedad2'),
               barbel(B, .95, .92, 3.2, -85, '#dedad2')]
    return F

SCENE = {
    'curimbata': dict(band=(130, 250), speed=18, fps=8, crowd=90),
    'piraputanga': dict(band=(10, 160), speed=30, fps=9, crowd=90),
    'piracanjuba': dict(band=(40, 200), speed=28, fps=9, crowd=95),
    'golden_dorado': dict(band=(30, 200), speed=32, fps=9, crowd=110, rest=(0.6, 2.0)),
    'common_snook': dict(band=(80, 230), speed=24, fps=8, crowd=110, rest=(1.0, 3.0)),
    'florida_gar': dict(band=(10, 140), speed=14, fps=7, crowd=110, rest=(2.0, 5.0)),
    'pacu': dict(band=(60, 220), speed=18, fps=8, crowd=110),
    'pintado': dict(band=(190, 256), speed=16, fps=7, crowd=130, rest=(1.5, 4.0)),
    'gulf_sturgeon': dict(band=(200, 256), speed=14, fps=7, crowd=140, rest=(1.0, 3.0)),
}
