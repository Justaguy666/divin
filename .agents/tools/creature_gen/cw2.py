"""Cold Water batch 2 - cod family, mackerel, john dory, big wrasses, dogfish, wolffish, lumpfish, cuttlefish.
v5 Cel-Shading Redesign: Unique biological silhouettes (P per species), clean cel-shading (PILOT_DITH=0.0),
soft sel-out outlines, and eliminated shared GAD and WRASSE archetypes.
"""
import numpy as np
from swim import Fish, tooth, dorsal, anal, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from sp1 import bands, np_r
from tidy import tidy
from cw1 import wfins, gfins
import pal; pal.use('cw')
from pal import ramp

ALL = ['atlantic_cod', 'haddock', 'pollock', 'ling', 'atlantic_mackerel', 'john_dory', 'ballan_wrasse', 'tautog', 'lumpfish', 'spiny_dogfish',
       'atlantic_wolffish', 'common_cuttlefish']

def atlantic_cod():
    # Gadus morhua: heavy oceanic cod, olive-brown to greenish back densely leopard-spotted,
    # pale lateral line arching over pectoral, white belly, three dorsals and two anals, long chin barbel, square tail
    P = [(0, .28, -.28), (.10, .42, -.40), (.28, .78, -.74), (.46, .96, -.92), (.64, 1.0, -.96), (.78, .94, -.92), (.88, .74, -.74), (.95, .46, -.48), (1, .16, -.26)]
    F = Fish('atlantic_cod', 60, 15.0, P, bands('#4a5434', '#9e9a66', '#e4e2ce'), tilt=11, eye=(0.86, 0.36, 2, '#c8b880'))
    B = F.B; rng = np.random.RandomState(11)
    F.marks += [m_spot(B, u, t, .6, '#363c22') for u, t in zip(rng.uniform(.06, .86, 46), rng.uniform(.1, .7, 46))]
    F.marks += [m_stripe(B, .04, .80, [(0, .50), (.40, .46), (.70, .32), (.82, .32)], .6, '#e8e6d0')]
    F.fins += gfins(B, '#7c8254', s=1.4)
    F.gill = (.8, .2, .85, 1.6); F.mouth = (.6, 2.4); return F

def haddock():
    # Melanogrammus aeglefinus: dark purple-grey back, silver sides, black lateral line, dark blotch above pectoral
    # (devil's thumbprint), tall pointed first dorsal, slightly forked tail, small chin barbel
    P = [(0, .26, -.26), (.10, .40, -.38), (.28, .76, -.72), (.48, .96, -.92), (.64, 1.0, -.94), (.78, .92, -.88), (.88, .70, -.68), (.95, .42, -.44), (1, .14, -.22)]
    F = Fish('haddock', 54, 14.0, P, bands('#3a3e4c', '#a6acb8', '#e8eaee'), tilt=11, eye=(0.86, 0.36, 2, '#c8c8c0'))
    B = F.B
    F.marks += [m_stripe(B, .04, .82, [(0, .50), (.40, .44), (.70, .30), (.82, .30)], .7, '#161820'),
                m_spot(B, .68, .44, 1.7, '#161622')]
    fins = gfins(B, '#767a86', s=1.3, cau=('emarg', 6.0))
    fins[1] = dorsal(B, .58, .70, 6.8, 'tri', col='#767a86', lean=0.55, n=6)
    F.fins += fins; F.gill = (.8, .2, .85, 1.6); F.mouth = (.6, 2.0); return F

def pollock():
    # Pollachius pollachius (pollack): streamlined cod with a projecting lower jaw and no barbel, golden-olive to bronze back,
    # silvery sides, dark lateral line curving up over pectoral, three dorsals and two anals, slightly forked tail
    P = [(0, .28, -.28), (.10, .42, -.40), (.28, .80, -.76), (.46, .98, -.94), (.62, 1.0, -.98), (.76, .92, -.92), (.88, .70, -.74), (.95, .42, -.52), (1, .10, -.36)]
    F = Fish('pollock', 56, 13.4, P, bands('#565230', '#b6ae7a', '#e4e0cc'), tilt=11, eye=(0.86, 0.38, 2, '#c8b880'))
    B = F.B
    F.marks += [m_stripe(B, .04, .84, [(0, .50), (.50, .46), (.72, .26), (.84, .26)], .7, '#282612')]
    fins = gfins(B, '#968c62', s=1.3, cau=('emarg', 6.4))
    fins = fins[:-1]
    F.fins += fins; F.gill = (.8, .2, .85, 1.6); F.mouth = (.6, 2.6); return F

def ling():
    # Molva molva: long, eel-like cod, mottled brown and olive, long second dorsal and anal both edged white,
    # dark spot at rear of first dorsal, chin barbel, rounded tail
    P = [(0, .30, -.30), (.06, .50, -.50), (.20, .84, -.84), (.40, 1.0, -1.0), (.60, 1.0, -1.0), (.78, .94, -.94), (.90, .74, -.78), (.96, .46, -.54), (1, .18, -.32)]
    F = Fish('ling', 80, 10.0, P, bands('#4a4430', '#8c805c', '#d6ceb2'), tilt=7, eye=(0.88, 0.36, 2, '#c8b080'))
    B = F.B; rng = np.random.RandomState(12)
    F.marks += [m_spot(B, u, t, 1.4 + .8 * rng.rand(), -1) for u, t in zip(rng.uniform(.04, .86, 22), rng.uniform(.12, .7, 22))]
    white = [(lambda X, Y, B=B: (Y > B.top(np.clip(X, 0, B.L)) + 2.2) | (Y < B.bot(np.clip(X, 0, B.L)) - 2.0), '#e8e8e0')]
    d1 = dorsal(B, .66, .76, 3.2, 'round', col='#706448', n=6)
    d1['band'] = [(lambda X, Y, B=B: X < .69 * B.L, '#16140e')]
    d2 = dorsal(B, .04, .64, 2.4, 'flat', col='#706448', n=26, lean=0.1); d2['band'] = white
    a = anal(B, .04, .56, 2.2, 'flat', col='#7a6e50', n=22, lean=0.1); a['band'] = white
    F.fins += [caudal(B, 'round', 5.6, col='#706448'), d1, d2, a, pelvic(B, .80, 2.6, col='#8a7e5e'), pectoral(B, .78, .5, 4.0, col='#9a8e6c'), barbel(B, .95, .96, 2.4, -80, '#8a7e5e')]
    F.gill = (.82, .2, .85, 1.6); F.mouth = (.6, 3.0); return F

def atlantic_mackerel():
    # Scomber scombrus: torpedo-shaped, iridescent teal-blue back with bold dark wavy tiger bars, silver-white belly,
    # two small dorsals set far apart, row of little finlets before deeply forked tail
    P = [(0, .20, -.20), (.08, .36, -.34), (.24, .74, -.72), (.44, .98, -.96), (.60, 1.0, -.98), (.74, .90, -.88), (.86, .66, -.62), (.94, .40, -.34), (1, .12, -.10)]
    F = Fish('atlantic_mackerel', 46, 8.6, P, bands('#247884', '#bdd6d2', '#f0f2ee', sig=('back',)), tilt=11, eye=(0.86, 0.42, 2, '#d0d8d0'))
    B = F.B
    F.marks += [m_stripe(B, u, u + .12, [(u, .02), (u + .04, .30), (u + .08, .10), (u + .12, .42)], 1.3, '#0c1c22') for u in np_r(.08, .68, 7)]
    F.fins += [caudal(B, 'deepfork', 7.0, col='#56767c'), dorsal(B, .54, .66, 3.2, 'tri', col='#46666c', lean=0.4, n=6), dorsal(B, .30, .38, 2.4, 'tri', col='#56767c', n=4),
               anal(B, .28, .36, 2.2, 'tri', col='#96acac', n=4)]
    F.fins += [tooth(B, u, 0, ln=0.3, gap=0.3, col='#46666c') for u in np_r(.08, .24, 4)] + [tooth(B, u, 1, ln=0.3, gap=0.3, col='#869c9c') for u in np_r(.08, .24, 4)]
    F.fins += [pelvic(B, .66, 2.2, col='#c4d0cc'), pectoral(B, .80, .50, 2.8, col='#769496')]
    F.gill = (.82, .2, .85, 1.3); F.mouth = (.56, 1.6); return tidy(F, 4)

def john_dory():
    # Zeus faber: very deep, thin, oval body, olive-grey to golden with wavy lines, big black eyespot ringed pale yellow in middle of
    # flank, long spiny dorsal rays trailing filaments, huge upturned protrusible mouth
    P = [(0, .20, -.20), (.08, .40, -.40), (.20, .76, -.76), (.36, .98, -.98), (.52, 1.0, -1.0), (.66, .92, -.92), (.78, .76, -.74), (.88, .54, -.50), (.95, .34, -.30), (1, .20, -.18)]
    F = Fish('john_dory', 36, 26.0, P, bands('#56563e', '#b6aa7e', '#d8ccaa'), tilt=13, eye=(0.84, 0.36, 2, '#d8c070'))
    B = F.B
    F.marks += [m_spot(B, .52, .52, 3.0, '#ebd88e'), m_spot(B, .52, .52, 2.2, '#121210')]
    F.marks += [m_stripe(B, .14, .78, [(.14, t), (.40, t + .05), (.60, t - .04), (.78, t)], .6, -1) for t in (.24, .76)]
    spines = dorsal(B, .48, .74, 9.2, 'spiny', col='#787254', lean=0.9, n=10)
    F.fins += [caudal(B, 'round', 6.4, col='#88825e'), spines, dorsal(B, .14, .46, 4.0, 'round', col='#88825e', lean=0.4, n=10), anal(B, .14, .44, 3.8, 'round', col='#88825e', n=10),
               pelvic(B, .66, 6.0, col='#666046'), pectoral(B, .76, .52, 3.6, col='#a49c78')]
    F.mouth = (.40, 3.0); return F

def ballan_wrasse():
    # Labrus bergylta: big, thick-lipped wrasse, green-brown to reddish-brown, every scale with a pale centre so flank is covered in
    # pale spots, mottled darker, long spiny-soft dorsal, rounded tail
    P = [(0, .36, -.36), (.10, .52, -.50), (.30, .88, -.84), (.50, 1.0, -.96), (.68, 1.0, -.96), (.82, .92, -.86), (.92, .70, -.62), (.97, .44, -.40), (1, .16, -.24)]
    F = Fish('ballan_wrasse', 46, 14.5, P, bands('#3c4a2e', '#7a7a4a', '#c8b88a'), tilt=12, eye=(0.85, 0.36, 2, '#c8803a'))
    B = F.B; rng = np.random.RandomState(13)
    F.marks += [m_spot(B, u, t, 1.6 + .6 * rng.rand(), -1) for u, t in zip(rng.uniform(.10, .70, 8), rng.uniform(.15, .75, 8))]
    F.marks += [m_spot(B, u, t, .45, '#dad2ac') for k, t in enumerate((.24, .36, .48, .60, .72)) for u in np_r(.08 + (k % 2) * .04, .76, 9)]
    F.fins += wfins(B, '#6c6a44', d=(.18, .76, 4.6), a=(.14, .38, 4.0), cau=('round', 7.4))
    F.gill = (.76, .2, .85, 1.5); F.mouth = (.56, 1.6); return F

def tautog():
    # Tautoga onitis (blackfish): stout wrasse with steep rounded forehead and thick lips, dark grey-black to olive with darker blotches,
    # pale chin, long spiny-soft dorsal, rounded tail
    P = [(0, .36, -.36), (.10, .50, -.48), (.30, .86, -.82), (.50, 1.0, -.96), (.66, 1.0, -.96), (.80, .96, -.84), (.90, .80, -.60), (.96, .54, -.40), (1, .20, -.28)]
    F = Fish('tautog', 44, 15.0, P, bands('#262824', '#4a4c44', '#88887a'), tilt=13, eye=(0.85, 0.34, 2, '#c8a050'))
    B = F.B; rng = np.random.RandomState(14)
    F.marks += [m_spot(B, u, t, 1.6 + .6 * rng.rand(), -1) for u, t in zip(rng.uniform(.10, .70, 9), rng.uniform(.15, .75, 9))] + [m_region(B, .90, 1.0, .70, 1.0, '#c8c4b4')]
    F.fins += wfins(B, '#464840', d=(.18, .76, 4.8), a=(.14, .38, 4.2), cau=('round', 7.4))
    F.gill = (.76, .2, .85, 1.5); F.mouth = (.60, 1.6); return F

def lumpfish():
    # Cyclopterus lumpus: globular, almost round fish with three rows of bony knobs along each side, a skin-covered hump instead of a
    # first dorsal, small soft second dorsal and anal near tail, blue-grey to green, sucker disc underneath
    P = [(0, .36, -.36), (.08, .60, -.58), (.20, .90, -.86), (.40, 1.04, -1.0), (.58, 1.18, -1.0), (.72, 1.10, -.96), (.84, .88, -.80), (.93, .60, -.56), (1, .28, -.30)]
    F = Fish('lumpfish', 30, 20.0, P, bands('#3a5656', '#76928e', '#b4c2ae'), tilt=12, eye=(0.84, 0.40, 2, '#c8b880'))
    B = F.B
    F.marks += [m_spot(B, u, t, .7, '#cee0d6') for t in (.08, .44, .80) for u in np_r(.18, .78, 6)] + [m_spot(B, u, t, .4, '#243434') for t in (.09, .45, .81) for u in np_r(.18, .78, 6)]
    F.fins += [caudal(B, 'round', 6.0, col='#5a7674'), dorsal(B, .14, .30, 3.6, 'round', col='#5a7674', n=6), anal(B, .14, .28, 3.2, 'round', col='#66827e', n=6),
               pectoral(B, .78, .60, 4.4, width=0.55, col='#76928a')]
    F.mouth = (.50, 1.4); return F

def spiny_dogfish():
    # Squalus acanthias: slender little shark, slate grey with rows of small white spots along flanks, pale belly, a sharp spine in
    # front of each of two dorsal fins, no anal fin, pointed snout, big green eye, tail with longer upper lobe
    P = [(0, .26, -.24), (.08, .42, -.38), (.22, .74, -.68), (.42, .98, -.92), (.60, 1.0, -.94), (.76, .90, -.86), (.88, .66, -.64), (.95, .40, -.44), (1, .14, -.28)]
    F = Fish('spiny_dogfish', 72, 10.0, P, bands('#464e54', '#889094', '#d6dada'), tilt=8, eye=(0.86, 0.36, 2, '#88b69c'))
    B = F.B
    F.marks += [m_spot(B, u, t, .6, '#e8ecec') for t, us in ((.30, np_r(.14, .74, 9)), (.46, np_r(.20, .68, 7))) for u in us]
    F.fins += [caudal(B, 'hetero', 9.6, col='#666e72', upper=1.3, lower=0.7), dorsal(B, .54, .64, 4.2, 'tri', col='#5a6266', lean=0.7, n=6),
               dorsal(B, .20, .29, 3.4, 'tri', col='#5a6266', lean=0.7, n=5), tooth(B, .645, 0, ln=1.1, gap=0.2, col='#e0e4e4'), tooth(B, .295, 0, ln=0.9, gap=0.2, col='#e0e4e4'),
               pelvic(B, .30, 2.8, col='#767e82'), pectoral(B, .72, .76, 5.6, ang=-30, width=0.42, col='#6a7276')]
    F.gill = (.74, .2, .7, 1.0); F.mouth = (.84, 1.6); return F

def atlantic_wolffish():
    # Anarhichas lupus: long, heavy, eel-like fish with big blunt head and strong protruding canine teeth, blue-grey to olive with ten or
    # more dark vertical bars, long dorsal fin running length of back, long anal, small rounded tail
    P = [(0, .26, -.26), (.06, .44, -.44), (.20, .80, -.80), (.40, .98, -.96), (.60, 1.0, -.98), (.78, 1.0, -.96), (.88, .90, -.86), (.95, .66, -.64), (1, .30, -.36)]
    F = Fish('atlantic_wolffish', 76, 13.0, P, bands('#3a4650', '#7a868e', '#b4bebe'), tilt=8, eye=(0.88, 0.34, 2, '#c8b890'))
    B = F.B
    F.marks += [m_bar(B, u, 2.2, .04, .74, '#262e36', lean=0.4) for u in np_r(.08, .76, 11)] + [m_region(B, .97, 1.0, .60, .92, '#e8e4d4')]
    F.fins += [caudal(B, 'round', 6.0, col='#5a666e'), dorsal(B, .06, .84, 3.6, 'flat', col='#5a666e', lean=0.1, n=32), anal(B, .06, .50, 3.0, 'flat', col='#667278', n=20),
               pectoral(B, .82, .70, 5.4, width=0.55, col='#727e86')]
    F.fins += [tooth(B, .985, 1, ln=0.8, gap=0.0, col='#ece8d8'), tooth(B, .965, 1, ln=0.6, gap=0.0, col='#ece8d8')]
    F.mouth = (.66, 3.6); return tidy(F, 4)

def common_cuttlefish():
    # Sepia officinalis: broad oval mantle fringed all round by thin rippling fin, zebra-striped brown and cream on back (male
    # display) with pale spots, big eye with W-shaped pupil, eight short arms held together in point in front of head
    P = [(0, .40, -.40), (.06, .70, -.70), (.20, .92, -.92), (.42, 1.0, -1.0), (.62, .96, -.96), (.70, .80, -.82), (.76, .86, -.86), (.82, .74, -.74), (.90, .46, -.48), (1, .14, -.18)]
    F = Fish('common_cuttlefish', 40, 15.0, P, bands('#56422e', '#a48664', '#d8c8b0'), tilt=10, eye=(0.78, 0.44, 3, '#d8c070'), backward=True)
    B = F.B
    F.marks += [m_bar(B, u, 1.0, .06, .44, '#362618', lean=-0.3) for u in np_r(.08, .62, 7)] + [m_dash(B, .06, .66, .50, .70, '#ece4d4', 2.0, 1.0)]
    F.marks += [m_spot(B, u, .70, .6, '#e0d4bc') for u in np_r(.12, .56, 5)]
    F.marks += [m_region(B, .83, 1.0, 0, 1, '#b49c80')] + [m_stripe(B, .84, 1.0, t, .5, '#66503c') for t in (.30, .50, .70)]
    df = dorsal(B, .02, .68, 2.8, 'flat', col='#d8c8ac', lean=0.0, n=30, amp=0.9, alpha=(200, 150)); df['wave'] = 3.0
    af = anal(B, .02, .68, 2.8, 'flat', col='#d8c8ac', lean=0.0, n=30, amp=0.9, alpha=(200, 150)); af['wave'] = 3.0
    F.fins += [df, af] + [barbel(B, .98, t, 2.6, a, '#b49c80', thick=0.55) for t, a in ((.30, 12), (.50, 0), (.70, -12))]
    return F

SCENE = {
    'atlantic_cod': dict(band=(120, 250), speed=18, fps=8, crowd=110, rest=(1.0, 3.0)),
    'haddock': dict(band=(140, 250), speed=18, fps=8, crowd=100),
    'pollock': dict(band=(40, 200), speed=24, fps=8, crowd=100),
    'ling': dict(band=(190, 256), speed=12, fps=7, crowd=130, rest=(2.0, 5.0)),
    'atlantic_mackerel': dict(band=(0, 140), speed=34, fps=9, crowd=70),
    'john_dory': dict(band=(60, 220), speed=10, fps=7, crowd=80, rest=(2.0, 5.0)),
    'ballan_wrasse': dict(band=(120, 245), speed=14, fps=8, crowd=90, rest=(1.0, 3.0)),
    'tautog': dict(band=(140, 250), speed=14, fps=8, crowd=85, rest=(1.0, 3.0)),
    'lumpfish': dict(band=(100, 240), speed=8, fps=7, crowd=65, rest=(2.0, 5.0)),
    'spiny_dogfish': dict(band=(80, 240), speed=20, fps=7, crowd=120),
    'atlantic_wolffish': dict(band=(200, 258), speed=10, fps=6, crowd=130, rest=(2.0, 5.0)),
    'common_cuttlefish': dict(band=(80, 230), speed=10, fps=7, crowd=80, rest=(1.5, 4.0)),
}
