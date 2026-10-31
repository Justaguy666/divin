"""Clear Spring batch 1 - small swimmers.
Redesigned with unique silhouettes, dedicated palettes and clean cel-shading.
"""
import numpy as np
import swim as S
from swim import Fish, m_dash, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly
from pal import ramp, FAM, fc
from v3h import m_hline, scatter, fin_spots, trail

ALL = ['buenos_aires_tetra', 'yellowtail_lambari', 'moenkhausia_bonita', 'coastal_shiner',
       'ironcolor_shiner', 'spotted_pyrrhulina', 'seminole_killifish', 'swamp_darter',
       'tidewater_silverside', 'florida_flagfish', 'sailfin_molly']

def bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.68, 0.7), sig=()):
    from pal import lab, hexl, FAM
    if belly not in FAM: b = lab(belly); b[0] = min(b[0], 0.86); belly = hexl(b)
    R = lambda c, s: list(FAM[c]) if c in FAM else ramp(c, sig=s)
    return [(b1[0], b1[1], R(back, 'back' in sig)), (b2[0], b2[1], R(flank, 'flank' in sig)), (1.01, 1.01, R(belly, 'belly' in sig))]

def np_r(a, b, n): return [a + (b - a) * i / (n - 1) for i in range(n)]

def buenos_aires_tetra():
    # 1. Buenos Aires Tetra: sleek athletic tetra, luminous silver, fire-red fins, black cross
    P = [(0, .30, -.30), (.1, .42, -.40), (.28, .74, -.70), (.48, .96, -.90), (.62, 1, -.94), (.74, .92, -.86), (.86, .70, -.66), (.94, .42, -.38), (1, .06, -.06)]
    back = ['#203642', '#365260', '#567888', '#80a2b2', '#bed6e2', '#edf4f8']
    flank = ['#243a44', '#3e5c66', '#648692', '#92b2be', '#cce2ea', '#f2f8fa']
    belly = ['#304650', '#4a6672', '#708e9a', '#9ebcc6', '#d6e8f0', '#f6fafc']
    F = Fish('buenos_aires_tetra', 25, 11.2, P, [(0.32, 0.34, back), (0.82, 0.82, flank), (1.01, 1.01, belly)], eye=(0.82, 0.36, 2, '#e0a830'))
    B = F.B; red = '#e23824'; blk = '#14181c'
    F.marks += [m_poly(B, [(0, .32), (.17, .44), (.17, .56), (0, .68)], blk), m_bar(B, .07, 1.6, .14, .86, blk),
                m_stripe(B, .18, .60, .44, 1.0, '#d8edf4'), m_spot(B, .76, .35, 1.2, '#3a6474')]
    tail = caudal(B, 'fork', 7.6, col=red, sig=True)
    tail['band'] = [(lambda X, Y, B=B: (X < 0) & (abs(Y - (B.top(0) + B.bot(0)) / 2) < 0.9), blk)]
    F.fins += [tail, dorsal(B, .42, .6, 4.6, 'tri', col='#f0a89c', lean=0.6), adipose(B, .14, 2.0, 1.6, col=red, sig=True),
               anal(B, .1, .36, 3.6, 'tri', col=red, sig=True, lean=0.6), pelvic(B, .5, 2.8, col=red, sig=True), pectoral(B, .76, .64, 3.0, col='#cce2ea')]
    return F

def yellowtail_lambari():
    # 2. Yellowtail Lambari: hunched rhomboid body, sparkling steel blue, glowing amber tail, bold humeral blotch
    P = [(0, .34, -.34), (.12, .48, -.46), (.28, .82, -.80), (.45, 1.0, -.98), (.60, .98, -.95), (.76, .86, -.80), (.88, .62, -.54), (.95, .34, -.28), (1, .08, -.06)]
    back = ['#1e2a38', '#344658', '#52687e', '#7a92a8', '#b8cce0', '#e4eff8']
    flank = ['#223242', '#3a4e60', '#5c748a', '#88a4bc', '#c4d8e8', '#eef4fa']
    belly = ['#2c3e4e', '#465a6c', '#6a8094', '#96acbe', '#d0e0ec', '#f4f8fc']
    F = Fish('yellowtail_lambari', 26, 12.8, P, [(0.32, 0.34, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], eye=(0.82, 0.37, 2, '#e8b838'))
    B = F.B; amb = '#ffbe18'; blk = '#12161a'
    F.marks += [m_spot(B, .72, .38, 1.6, blk, aspect=2.0), m_poly(B, [(0, .5), (.07, .36), (.14, .5), (.07, .64)], blk),
                m_stripe(B, .12, .64, [(0, .5), (.65, .48)], 1.1, '#50667a')]
    F.fins += [caudal(B, 'fork', 7.8, col=amb, sig=True), dorsal(B, .4, .6, 4.6, 'tri', col='#b8cce0', lean=0.6), adipose(B, .14, 1.8, 1.5, col=amb, sig=True),
               anal(B, .12, .38, 3.4, 'tri', col=amb, sig=True), pelvic(B, .5, 2.6, col='#ffd454', sig=True), pectoral(B, .76, .64, 3.0, col='#c4d8e8')]
    return F

def moenkhausia_bonita():
    # 3. Moenkhausia Bonita: high willow-leaf emerald disc, ruby red eye, snow-white fin tips
    P = [(0, .28, -.28), (.12, .42, -.40), (.32, .88, -.84), (.50, 1.0, -.98), (.65, .96, -.94), (.78, .78, -.76), (.88, .54, -.48), (.95, .28, -.24), (1, .06, -.06)]
    back = ['#123224', '#24523c', '#3e7c5e', '#62a884', '#9ed6ba', '#dbf2e6']
    flank = ['#163a2a', '#2a5e46', '#468c66', '#6eb88c', '#a8e0be', '#e2f6ec']
    belly = ['#204634', '#366c52', '#549c74', '#7cc49c', '#bce8ce', '#ecfaf2']
    F = Fish('moenkhausia_bonita', 24, 12.2, P, [(0.30, 0.32, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], eye=(0.82, 0.36, 2, '#d81e18'))
    B = F.B
    F.marks += [m_poly(B, [(0, .28), (.15, .32), (.18, .5), (.15, .68), (0, .72)], '#0c1a14'),
                m_spot(B, .74, .38, 1.2, '#204a36', aspect=0.7),
                m_stripe(B, .2, .68, .46, 1.1, '#f0faf4')]
    dor = dorsal(B, .38, .58, 5.2, 'tri', col='#6eb88c', lean=0.6)
    dor['band'] = [(lambda X, Y, B=B: Y > B.top(X) + 3.4, '#f8fcfa')]
    an = anal(B, .1, .38, 3.6, 'tri', col='#6eb88c', lean=0.6)
    an['band'] = [(lambda X, Y, B=B: Y < B.bot(X) - 2.4, '#f8fcfa')]
    tail = caudal(B, 'fork', 6.8, col='#6eb88c')
    tail['band'] = [(lambda X, Y, B=B: (X < 0) & (X > -2.6) & (abs(Y - (B.top(0) + B.bot(0)) / 2) < 1.2), '#0c1a14')]
    F.fins += [tail, dor, adipose(B, .14, 1.8, 1.4, col='#62a884'), an, pelvic(B, .5, 2.4, col='#a8e0be'), pectoral(B, .76, .64, 2.8, col='#a8e0be')]
    return F

def coastal_shiner():
    # 4. Coastal Shiner: straight slender minnow, straw-gold back, pearl flank, dusky line to round tail spot
    P = [(0, .30, -.30), (.1, .40, -.38), (.28, .72, -.70), (.46, .92, -.90), (.62, .96, -.94), (.76, .88, -.86), (.88, .66, -.62), (.95, .38, -.34), (1, .06, -.08)]
    back = ['#382a14', '#584422', '#846636', '#b08c50', '#d8bc84', '#f4e6c2']
    flank = ['#3c321e', '#5c4e32', '#86744c', '#b09e6c', '#d6c89c', '#f4ecd0']
    belly = ['#443c2c', '#665c46', '#8e8266', '#b6aa8c', '#dcd4be', '#f6f2e4']
    F = Fish('coastal_shiner', 25, 8.4, P, [(0.38, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], eye=(0.83, 0.4, 2, '#e0ca80'))
    B = F.B
    F.marks += [m_stripe(B, .08, .80, [(0, .5), (.6, .5), (.8, .48)], 1.5, '#423018'),
                m_spot(B, .04, .5, 1.5, '#161008')]
    F.fins += [caudal(B, 'fork', 6.8, col='#d6c89c'), dorsal(B, .4, .6, 3.8, 'tri', col='#d6c89c', lean=0.6),
                anal(B, .2, .34, 2.6, 'tri', col='#e2d8b8'), pelvic(B, .5, 2.2, col='#e2d8b8'), pectoral(B, .78, .64, 2.8, col='#e2d8b8')]
    return F

def ironcolor_shiner():
    # 5. Ironcolor Shiner: bold black velvet stripe crowned by metallic gold line, peach flush on lower flank
    P = [(0, .32, -.32), (.12, .42, -.40), (.3, .74, -.72), (.48, .94, -.92), (.64, .98, -.96), (.78, .90, -.86), (.88, .68, -.64), (.96, .40, -.36), (1, .08, -.08)]
    back = ['#202e3a', '#344654', '#506676', '#7690a2', '#aec4d6', '#e0ecf6']
    flank = ['#263642', '#3e505e', '#5e7282', '#869eb0', '#bed0e0', '#eaf0f8']
    belly = ['#303c44', '#485660', '#6c7c88', '#94a4b0', '#c8d6e0', '#f0f4f8']
    F = Fish('ironcolor_shiner', 24, 9.0, P, [(0.34, 0.36, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], eye=(0.83, 0.42, 2, '#f0d060'))
    B = F.B
    F.marks += [m_stripe(B, 0, 1.0, [(0, .52), (.5, .55), (1, .5)], 2.4, '#101418'),
                m_stripe(B, .1, .88, [(0, .30), (1, .29)], 1.3, '#f8df90')]
    peach_ramp = ['#5a2410', '#883c1e', '#ba5830', '#e47a4c', '#fca884', '#fed4c2']
    F.patches.append((lambda X, Y, U, T: (T > .70) & (U > .22) & (U < .80), peach_ramp))
    F.fins += [caudal(B, 'fork', 6.4, col='#e47a4c', sig=True), dorsal(B, .4, .6, 3.8, 'tri', col='#e0a890', lean=0.6),
               anal(B, .2, .34, 2.8, 'tri', col='#e47a4c', sig=True), pelvic(B, .5, 2.4, col='#fca884', sig=True), pectoral(B, .78, .66, 3.0, col='#d0e0ec')]
    return F

def spotted_pyrrhulina():
    # 6. Spotted Pyrrhulina: surface cylindrical fish, flat top, unequal tail lobes, rust dots, spotted dorsal
    P = [(0, .30, -.30), (.1, .42, -.38), (.3, .76, -.72), (.5, .96, -.90), (.66, .98, -.94), (.82, .88, -.84), (.92, .64, -.56), (.97, .32, -.26), (1, .06, -.06)]
    back = ['#362410', '#563c1e', '#805c32', '#ae824c', '#d6b07c', '#f2dcb6']
    flank = ['#3a2c18', '#5a4628', '#84683e', '#b0905c', '#d6be90', '#f4e8cc']
    belly = ['#423624', '#64543a', '#8e7c5a', '#b8a680', '#ded0b0', '#f8f2e0']
    F = Fish('spotted_pyrrhulina', 25, 8.8, P, [(0.36, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], eye=(0.83, 0.42, 2, '#e8a840'))
    B = F.B; red = '#c43420'
    F.marks += [m_stripe(B, .74, 1.0, [(.74, .5), (1, .46)], 1.6, '#26180a')]
    F.marks += [m_spot(B, u, t, 0.9, red) for u, t in ((.22, .46), (.38, .46), (.54, .46), (.30, .68), (.46, .68), (.62, .66))]
    dor = dorsal(B, .44, .62, 4.8, 'tri', col='#d6be90', lean=0.5)
    dor['band'] = [(lambda X, Y, B=B: (X > .48 * B.L) & (X < .58 * B.L) & (Y > B.top(.53 * B.L) + 1.0) & (Y < B.top(.53 * B.L) + 3.2), '#140c06')]
    F.fins += [caudal(B, 'fork', 7.4, col='#d6be90', upper=1.45, lower=0.8), dor,
               anal(B, .18, .32, 3.2, 'tri', col='#e87e46', sig=True), pelvic(B, .52, 2.6, col='#ec925c', sig=True), pectoral(B, .78, .62, 2.8, col='#ded0b0')]
    return F

def seminole_killifish():
    # 7. Seminole Killifish: robust cylindrical body, upturned mouth, rear-set fins, truncate paddle tail
    P = [(0, .36, -.36), (.12, .46, -.44), (.3, .76, -.76), (.5, .94, -.96), (.66, .98, -.96), (.8, .90, -.86), (.92, .72, -.64), (.97, .46, -.34), (1, .24, -.06)]
    back = ['#1a322c', '#2c5048', '#46746a', '#6aa094', '#9ac8be', '#d4ece6']
    flank = ['#1e3a34', '#325c52', '#4e8478', '#74b0a4', '#a8d8ce', '#def2ec']
    belly = ['#284640', '#406c62', '#60948a', '#88c0b4', '#bee0d8', '#ecfaf6']
    F = Fish('seminole_killifish', 27, 10.4, P, [(0.34, 0.36, back), (0.82, 0.82, flank), (1.01, 1.01, belly)], tilt=20, eye=(0.81, 0.34, 2, '#d0c888'))
    B = F.B; d = '#14201c'
    F.marks += [m_spot(B, u, t, 0.85, d) for u, t in ((.14, .42), (.24, .56), (.32, .40), (.40, .58), (.48, .44))]
    tail = caudal(B, 'truncate', 6.2, col='#74b0a4')
    tail['band'] = [(lambda X, Y: X < -4.8, '#243834')]
    F.fins += [tail, dorsal(B, .22, .42, 4.0, 'round', col='#74b0a4', lean=0.5), anal(B, .2, .4, 3.8, 'round', col='#74b0a4'),
               pelvic(B, .5, 2.4, col='#a8d8ce'), pectoral(B, .76, .6, 3.2, col='#a8d8ce')]
    return F

def swamp_darter():
    # 8. Swamp Darter: bottom percher on big fan pectorals, saddle camouflage, teardrop under eye
    P = [(0, .32, -.32), (.1, .42, -.40), (.28, .74, -.72), (.48, .96, -.90), (.66, 1.0, -.94), (.8, .86, -.82), (.9, .62, -.54), (.96, .34, -.30), (1, .08, -.10)]
    back = ['#382818', '#584028', '#826242', '#b08a62', '#d6b692', '#f2e0ca']
    flank = ['#3c2e1e', '#5e4832', '#886c4e', '#b69470', '#d8c0a0', '#f4e8d4']
    belly = ['#443628', '#685440', '#927c62', '#bea88a', '#e0d0ba', '#f8f0e4']
    F = Fish('swamp_darter', 22, 8.0, P, [(0.36, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=20, eye=(0.79, 0.36, 2, '#d4bc78'))
    B = F.B; d = '#26180a'
    F.marks += [m_spot(B, u, .50, 1.1, d, aspect=1.2) for u in (.20, .36, .52, .68)]
    F.marks += [m_bar(B, .85, 1.2, .55, .98, '#1a1006', lean=0.8), m_bar(B, .03, 1.4, .25, .75, '#160e06')]
    F.fins += [caudal(B, 'round', 5.2, col='#b69470'), dorsal(B, .48, .66, 3.0, 'spiny', col='#886c4e', lean=0.3),
               dorsal(B, .22, .44, 2.8, 'round', col='#b69470', lean=0.4), anal(B, .22, .36, 2.4, 'round', col='#d8c0a0'),
               pelvic(B, .6, 2.4, col='#d8c0a0'), pectoral(B, .74, .5, 4.6, width=0.65, col='#bea88a')]
    return F

def tidewater_silverside():
    # 9. Tidewater Silverside: razor-thin translucent needle, metallic silver racing stripe, turquoise eye
    P = [(0, .30, -.30), (.1, .40, -.38), (.3, .72, -.70), (.5, .90, -.90), (.68, .94, -.92), (.82, .80, -.74), (.92, .52, -.44), (.97, .28, -.20), (1, .08, -.04)]
    back = ['#163230', '#28504c', '#407670', '#62a49c', '#98d2ca', '#d8f4ee']
    flank = ['#1a3836', '#2c5854', '#48807a', '#70b0aa', '#a6dcd6', '#e0f6f2']
    belly = ['#224240', '#366460', '#56908a', '#82c0ba', '#b8e4e0', '#ecfaf8']
    F = Fish('tidewater_silverside', 27, 7.2, P, [(0.34, 0.36, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=20, eye=(0.83, 0.42, 3, '#48d8c8'))
    B = F.B
    F.marks += [m_stripe(B, .04, .84, [(0, .52), (.8, .48)], 1.5, '#ffffff'),
                m_stripe(B, .04, .82, [(0, .36), (.8, .32)], 1.0, '#1c5e52')]
    F.fins += [caudal(B, 'deepfork', 7.0, col='#a6dcd6'), dorsal(B, .5, .58, 2.2, 'tri', col='#a6dcd6', lean=0.4),
               dorsal(B, .3, .42, 3.0, 'tri', col='#a6dcd6', lean=0.6), anal(B, .2, .48, 2.8, 'long', col='#a6dcd6'),
               pelvic(B, .54, 2.0, col='#b8e4e0'), pectoral(B, .8, .4, 3.2, ang=-15, col='#b8e4e0')]
    return F

def florida_flagfish():
    # 10. Florida Flagfish: stubby pug-nosed square killifish, red & turquoise flag stripes, long dorsal
    P = [(0, .42, -.42), (.12, .56, -.54), (.28, .88, -.86), (.46, 1.0, -.98), (.62, 1.0, -.98), (.76, .90, -.86), (.88, .68, -.62), (.95, .42, -.36), (1, .12, -.08)]
    back = ['#143834', '#245a54', '#3c847c', '#5eb2a8', '#8ed6ce', '#d0f2ee']
    flank = ['#18403c', '#2c6660', '#48948c', '#6ec4bc', '#9ee2dc', '#dcf6f4']
    belly = ['#204a46', '#36726c', '#56a29a', '#80cfc8', '#b0eae4', '#ecfaf8']
    F = Fish('florida_flagfish', 25, 13.6, P, [(0.32, 0.36, back), (0.86, 0.86, flank), (1.01, 1.01, belly)], tilt=15, eye=(0.81, 0.38, 2, '#e0b840'))
    B = F.B; red = '#d83420'
    F.marks += [m_hline(B, .10, .76, y, 1.0, red) for y in (-1.4, -3.8)] + [m_spot(B, .5, .38, 1.8, '#0e201c')]
    dor = dorsal(B, .22, .66, 5.0, 'round', col='#5eb2a8', lean=0.4, n=14)
    dor['band'] = [(lambda X, Y, B=B: (X > .24 * B.L) & (X < .36 * B.L) & (Y > B.top(.3 * B.L) + 1.0) & (Y < B.top(.3 * B.L) + 3.2), '#0e201c')]
    F.fins += [caudal(B, 'round', 6.6, col='#6ec4bc'), dor, anal(B, .2, .44, 4.0, 'round', col='#e46038', sig=True),
               pelvic(B, .56, 2.6, col='#9ee2dc'), pectoral(B, .74, .58, 3.2, col='#9ee2dc')]
    return F

def sailfin_molly():
    # 11. Sailfin Molly: gigantic sail dorsal with fiery amber crest, azure steel body, rows of gold scale spots
    P = [(0, .44, -.44), (.12, .58, -.56), (.3, .86, -.84), (.48, .98, -.96), (.64, 1.0, -.96), (.78, .90, -.86), (.88, .66, -.58), (.95, .40, -.30), (1, .14, -.06)]
    back = ['#1a2e3e', '#2e485e', '#486a86', '#6c92b2', '#a0c4e0', '#d8eaf6']
    flank = ['#1e3446', '#345068', '#527694', '#7aa4c4', '#b0d2ea', '#e4f0fa']
    belly = ['#284054', '#405e78', '#6286a2', '#8eb2ce', '#c2def0', '#ecf6fc']
    F = Fish('sailfin_molly', 27, 11.8, P, [(0.32, 0.36, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=15, eye=(0.82, 0.4, 2, '#e8c850'))
    B = F.B; amb = '#ff9e18'
    F.marks += [m_spot(B, u, t, 0.75, '#f4d058') for u, t in ((.2, .4), (.34, .56), (.48, .4), (.62, .56), (.28, .7), (.52, .72))]
    sail = dorsal(B, .28, .88, 9.2, 'sail', col='#527694', lean=-0.2, n=16)
    sail['band'] = [(lambda X, Y, B=B: (Y > B.top(X) + 7.0), amb)] + [(lambda X, Y, B=B, u=u: ((X - u * B.L) ** 2 + (Y - B.top(u * B.L) - 4.0) ** 2) < 1.4, '#142230') for u in (.44, .58, .72)]
    tail = caudal(B, 'round', 7.0, col='#527694')
    tail['band'] = [(lambda X, Y: X < -5.4, amb)]
    F.fins += [tail, sail, anal(B, .24, .38, 3.2, 'round', col='#7aa4c4'), pelvic(B, .5, 2.6, col='#b0d2ea'), pectoral(B, .76, .54, 3.4, col='#b0d2ea')]
    return F

SCENE = {
    'buenos_aires_tetra': dict(band=(40, 200), speed=26, fps=10, crowd=45),
    'coastal_shiner': dict(band=(20, 170), speed=30, fps=10, crowd=45),
    'ironcolor_shiner': dict(band=(40, 200), speed=28, fps=10, crowd=45),
    'moenkhausia_bonita': dict(band=(30, 200), speed=26, fps=10, crowd=45),
    'yellowtail_lambari': dict(band=(20, 180), speed=30, fps=10, crowd=50),
    'spotted_pyrrhulina': dict(band=(8, 120), speed=20, fps=9, crowd=45, rest=(0.8, 2.5)),
    'seminole_killifish': dict(band=(4, 110), speed=24, fps=9, crowd=55),
    'swamp_darter': dict(band=(196, 256), speed=12, fps=8, crowd=40, rest=(1.5, 4.0)),
    'tidewater_silverside': dict(band=(0, 80), speed=32, fps=11, crowd=45),
    'florida_flagfish': dict(band=(120, 240), speed=16, fps=8, crowd=50, rest=(0.8, 2.5)),
    'sailfin_molly': dict(band=(0, 120), speed=18, fps=8, crowd=55, rest=(0.6, 2.0)),
}
