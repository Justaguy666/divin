"""Cold Water batch 3 - bottom fishes: gurnard, monkfish, halibut, thornback ray, sculpins, snailfish, goby, shanny.
v5 Cel-Shading Redesign: Unique biological silhouettes (P per species), clean cel-shading (PILOT_DITH=0.0),
soft sel-out outlines, eliminated shared SCUL archetype, and authentic flatfish anatomy (2 eyes on ocular side for halibut).
"""
import math, numpy as np
import swim
from swim import Fish, tooth, dorsal, anal, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_dash
from sp1 import bands, np_r
from sp4 import _crawlfish
from parts import Crawler, part, line, ell, cap
from tidy import tidy
import pal; pal.use('cw')
from pal import ramp

ALL = ['red_gurnard', 'monkfish', 'atlantic_halibut', 'thornback_ray', 'sea_raven', 'shorthorn_sculpin', 'montagus_sea_snail', 'black_goby', 'radiated_shanny']
PH = [0, 1, 0, -1]
EYE = '#0c0e0c'
HI = '#fff0c4'

def red_gurnard():
    # Chelidonichthys cuculus: bright red gurnard with a steep armoured head, a row of tall plates along the lateral line, two dorsals,
    # big wing-like pectorals, and three free pectoral rays it uses like legs to walk over the bottom
    P = [(0, .30, -.30), (.10, .42, -.40), (.30, .74, -.74), (.50, .94, -.92), (.66, 1.0, -.98), (.80, 1.0, -1.0), (.90, .90, -1.0), (.96, .64, -.90), (1, .30, -.66)]
    F = Fish('red_gurnard', 36, 11.0, P, bands('#9c3422', '#d26846', '#ebd0bc', sig=('back', 'flank')), eye=(0.84, 0.28, 2, '#d8a050'))
    B = F.B
    F.marks += [m_dash(B, .06, .76, .40, 1.2, '#f0d8c8', 1.6, .80)] + [m_stripe(B, .78, .98, [(.78, .20), (.98, .50)], .6, -1)]
    F.fins += [caudal(B, 'emarg', 5.6, col='#c06048', sig=True),
               dorsal(B, .56, .74, 4.0, 'spiny', col='#c05a40', lean=0.3, n=8, sig=True),
               dorsal(B, .14, .52, 3.4, 'round', col='#c86a50', n=12, sig=True),
               anal(B, .12, .50, 2.8, 'round', col='#d08a70', n=12),
               pectoral(B, .74, .60, 6.4, ang=10, width=0.5, col='#8a6a7a'),
               pelvic(B, .70, 3.0, col='#d8a088')]
    for k, (u, a) in enumerate(((.84, -84), (.77, -96), (.70, -108))):
        b = barbel(B, u, 1.0, 3.8, a, '#e8b098', thick=0.45)
        b['amp'] = 1.2
        b['dir'] = np.array((1.0, 0.0))
        F.fins.append(b)
    F.mouth = (.70, 1.2)
    return tidy(_crawlfish(F), 10)

def monkfish():
    # Lophius piscatorius: huge flat head with a jutting lower jaw (no mouth line drawn, by request), a fishing-rod lure with a
    # fleshy flap on top of the head, fringed skin flaps round the jaw, body tapering to a small tail, arm-like pectorals, mottled brown
    P = [(0, .26, -.26), (.12, .34, -.36), (.30, .54, -.60), (.50, .80, -.86), (.66, .96, -1.0), (.80, 1.0, -1.0), (.90, .86, -1.0), (.96, .60, -.98), (1, .30, -.90)]
    F = Fish('monkfish', 56, 18.0, P, bands('#564630', '#88744e', '#c8b490'), eye=(0.86, 0.12, 2, '#c8a860'))
    B = F.B; rng = np.random.RandomState(21)
    F.marks += [m_spot(B, u, t, 1.4 + .8 * rng.rand(), -1) for u, t in zip(rng.uniform(.10, .90, 16), rng.uniform(.10, .70, 16))]
    F.fins += [caudal(B, 'truncate', 5.4, col='#66563c'),
               dorsal(B, .16, .32, 3.4, 'round', col='#66563c', n=7),
               anal(B, .14, .28, 2.8, 'round', col='#766648', n=6),
               dorsal(B, .58, .66, 2.6, 'spiny', col='#66563c', n=4),
               pectoral(B, .62, .86, 5.6, ang=14, width=0.5, col='#766648')]
    lure = barbel(B, .93, 0.0, 7.0, 75, '#887856', thick=0.5)
    flap = barbel(B, .99, -.62, 1.4, 20, '#d8c8a0', thick=0.7)
    fringe = [barbel(B, u, 1.0, l, a, '#988862') for u, l, a in ((.86, 1.2, -110), (.91, .8, -80), (.95, 1.4, -100))]
    for b in fringe:
        b['amp'] = 0.0
    F.fins += [lure, flap] + fringe
    return tidy(_crawlfish(F), 10)

def atlantic_halibut():
    # Hippoglossus hippoglossus: the largest flatfish, lying eyed-side up: 2 eyes clearly visible on ocular side,
    # mottled sandy camouflage with rich speckled light & dark contrast, rippling dorsal & anal fringes, concave tail
    P = [(0, .28, -.28), (.08, .50, -.50), (.24, .86, -.86), (.46, 1.0, -1.0), (.66, .96, -.96), (.82, .78, -.72), (.92, .52, -.42), (.97, .30, -.18), (1, .12, -.02)]
    eyes = [(0.88, 0.16, 2, '#d8c070'), (0.91, 0.32, 2, '#d8c070')]
    base = '#5c5a44'
    b = bands('#52503c', '#5c5a44', '#626048', b1=(0.4, 0.6), b2=(0.8, 0.9))
    F = Fish('atlantic_halibut', 60, 24.0, P, b, eye=eyes)
    F.lightc = (0.50, 0.18, 0.18, 1.0)
    F.tspan = 1.5
    B = F.B
    rng = np.random.RandomState(202)
    # Light sandy clusters
    F.marks += [m_spot(B, u, t, 1.6, '#7c785c') for u, t in zip(rng.uniform(.12, .82, 18), rng.uniform(.18, .82, 18))]
    # Dark centers inside some light spots (ocelli-like flatfish camo)
    F.marks += [m_spot(B, u, t, 0.7, '#383626') for u, t in zip(rng.uniform(.16, .78, 12), rng.uniform(.24, .76, 12))]
    # Additional dark charcoal spots
    F.marks += [m_spot(B, u, t, 1.4, '#383626') for u, t in zip(rng.uniform(.14, .80, 10), rng.uniform(.20, .80, 10))]
    F.marks += [m_stripe(B, .92, 1.0, [(.92, .58), (1.0, .54)], .6, '#26241c')]
    df = dorsal(B, .06, .90, 4.0, 'flat', col='#5a5842', lean=0.0, n=34, amp=0.9); df['wave'] = 3.0
    af = anal(B, .06, .76, 3.4, 'flat', col='#5a5842', lean=0.0, n=30, amp=0.9); af['wave'] = 2.5
    F.fins += [caudal(B, 'emarg', 6.4, col='#4e4c38'), df, af, pectoral(B, .80, .40, 3.4, col='#68664e')]
    F.mouth = (.56, 2.0)
    return tidy(_crawlfish(F), 10)

def thornback_ray():
    # Raja clavata: rhomboid disc lying on the bottom, seen slightly from above: brown with cream spots and dark marbling, a row of big
    # hooked thorns down the middle of the back and along the thick tail, two small dorsal fins near the tail tip, eyes and spiracles
    # raised on the head; the wing tips ripple
    top = ramp('#7a6448'); tailc = ramp('#6a5640'); cx, cy, rx = 42.0, 17.4, 16.0
    rng = np.random.RandomState(23)
    spots = [(lambda X, Y, p=p: (X - p[0]) ** 2 + ((Y - p[1]) * 1.8) ** 2 < 0.5, '#e0d0a8') for p in zip(rng.uniform(30, 56, 12), rng.uniform(12.4, 17.0, 12))]
    marb = [(lambda X, Y, p=p: ((X - p[0]) / 2.0) ** 2 + ((Y - p[1]) / 0.8) ** 2 < 1, -1) for p in zip(rng.uniform(30, 56, 7), rng.uniform(12.6, 16.6, 7))]
    def frame(f, idle):
        ph = PH[f] * (0.5 if idle else 1.0); xs = np.linspace(cx - rx, cx + rx, 50); q = (xs - cx) / rx
        s = np.clip(1 - np.abs(q), 0, 1) ** 0.75; s[0] = s[-1] = 0.0
        rip = 0.7 * ph * np.sin(2 * np.pi * (xs - cx) / 18.0) * (0.3 + 0.7 * np.abs(q))
        up = [(x, cy - 0.8 - 5.6 * si - 0.3 * r) for x, si, r in zip(xs, s, rip)]
        lo = [(x, cy + 0.8 + 1.6 * si + 0.6 * r) for x, si, r in zip(xs[::-1], s[::-1], rip[::-1])]
        rim = [(lambda X, Y: Y > cy + 0.9 + 0.0 * X, '#d8ccb0')]
        P = [part(up + lo, top, z=3, name='disc', marks=spots + marb + rim, lightc=(0.25, 0.35, 1.3, 1.2))]
        sw = 0.6 * ph
        tail = [(cx - rx + 2.0, cy + 0.2), (18.0, cy + 0.4), (8.0, cy + 0.6 + sw * 0.5), (1.6, cy + 0.4 + sw)]
        P.append(part(cap(tail, [1.6, 1.2, 0.9, 0.5]), tailc, z=2.5, tone=3, name='tail'))
        for x in (6.0, 10.0):
            yy = cy + 0.6 + sw * (0.5 if x > 8 else 0.9)
            P.append(part([(x - 1.2, yy - 0.6), (x + 0.4, yy - 2.6), (x + 1.4, yy - 0.6)], tailc, z=2.6, tone=2, name='df'))
        for x in np.arange(13.0, 26.0, 2.4):
            P.append(line([(x, cy - 0.8), (x + 0.4, cy - 1.8)], '#e8dcc0', z=2.7, w=0.45))
        for x in np.arange(30.0, 52.0, 2.6):
            yy = cy - 0.8 - 5.6 * (max(0, 1 - abs((x - cx) / rx)) ** 0.75)
            P.append(line([(x, yy + 0.3), (x + 0.3, yy - 0.7)], '#e8dcc0', z=3.4, w=0.45))
        return P, [(cx + 8.6, cy - 3.4, EYE), (cx + 8.6, cy - 4.4, HI), (cx + 6.4, cy - 3.6, '#3a2e20')]
    return Crawler('thornback_ray', frame, 62, 26)

def sea_raven():
    # Hemitripterus americanus: rough, prickly sculpin with ragged fleshy tabs on the head and chin, a tall ragged first dorsal, mottled
    # red-brown to yellowish, big fan pectorals barred dark, wide mouth
    P = [(0, .30, -.30), (.10, .44, -.42), (.30, .72, -.70), (.52, .96, -.92), (.68, 1.0, -1.0), (.82, 1.0, -1.0), (.92, .88, -.88), (.97, .60, -.72), (1, .28, -.52)]
    F = Fish('sea_raven', 36, 13.0, P, bands('#763822', '#b67448', '#e0c08c'), eye=(0.86, 0.22, 2, '#d8b050'))
    B = F.B; rng = np.random.RandomState(24)
    F.marks += [m_spot(B, u, t, 1.4 + .6 * rng.rand(), -1) for u, t in zip(rng.uniform(.08, .86, 12), rng.uniform(.10, .70, 12))] + \
               [m_spot(B, u, t, .45, '#f0d8a8') for u, t in zip(rng.uniform(.10, .80, 10), rng.uniform(.20, .80, 10))]
    d1 = dorsal(B, .54, .76, 6.4, 'spiny', col='#96482a', lean=0.3, n=9)
    d1['band'] = [(lambda X, Y: (np.round(X) + np.round(Y)) % 3 == 0, '#461e0e')]
    pec = pectoral(B, .78, .60, 6.0, width=0.6, col='#a45e38')
    pec['band'] = [(lambda X, Y: (np.round(X * .8) % 2) == 0, '#562816')]
    F.fins += [caudal(B, 'round', 5.6, col='#a45e38'), d1,
               dorsal(B, .16, .50, 3.8, 'round', col='#a45e38', n=12),
               anal(B, .12, .44, 3.2, 'round', col='#b67448', n=10),
               pec, pelvic(B, .74, 2.8, col='#c8905a')]
    F.fins += [barbel(B, u, 0.0, 1.6, a, '#c87a4a', thick=0.6) for u, a in ((.88, 70), (.94, 60), (.82, 85))] + \
              [barbel(B, .97, 1.0, 1.6, -70, '#c87a4a', thick=0.6)]
    F.mouth = (.62, 2.6)
    return tidy(_crawlfish(F), 10)

def shorthorn_sculpin():
    # Myoxocephalus scorpius: big-headed sculpin with short spines on the gill cover, broad fan pectorals, mottled dark brown and olive
    # with pale saddles, a pale-spotted reddish belly in breeding males, two dorsals
    P = [(0, .28, -.28), (.10, .38, -.38), (.28, .64, -.66), (.48, .86, -.88), (.66, 1.0, -1.0), (.80, 1.0, -1.0), (.90, .84, -.88), (.96, .58, -.70), (1, .24, -.46)]
    F = Fish('shorthorn_sculpin', 32, 12.5, P, bands('#3c3828', '#786c4a', '#c8784a', sig=('belly',)), eye=(0.86, 0.22, 2, '#c8a050'))
    B = F.B
    F.marks += [m_bar(B, u, 2.6, .0, .50, '#1c1a12', lean=0.4) for u in (.14, .36, .58)] + \
               [m_spot(B, u, .85, .55, '#f0e0c8') for u in np_r(.30, .70, 5)]
    pec = pectoral(B, .78, .60, 6.0, width=0.6, col='#686246')
    pec['band'] = [(lambda X, Y: (np.round(X * .8) % 2) == 0, '#26241a')]
    F.fins += [caudal(B, 'round', 5.0, col='#686246'),
               dorsal(B, .56, .74, 4.4, 'spiny', col='#5c583e', lean=0.3, n=8),
               dorsal(B, .16, .52, 3.4, 'round', col='#686246', n=12),
               anal(B, .12, .44, 2.8, 'round', col='#786e4e', n=10),
               pec, pelvic(B, .74, 2.6, col='#887c58'),
               tooth(B, .80, 0.0, ln=1.0, gap=0.0, col='#3c3828')]
    F.mouth = (.62, 2.4)
    return tidy(_crawlfish(F), 10)

def montagus_sea_snail():
    # Liparis montagui: small tadpole-shaped snailfish with soft loose skin, a round head and tapering body, reddish-brown to yellow
    # with fine dark speckles, a long dorsal and anal running to the rounded tail, a sucker disc under the throat
    P = [(0, .26, -.26), (.12, .36, -.38), (.32, .62, -.66), (.54, .86, -.88), (.72, 1.0, -1.0), (.86, 1.0, -.98), (.94, .80, -.80), (.98, .50, -.56), (1, .20, -.36)]
    F = Fish('montagus_sea_snail', 24, 8.4, P, bands('#88582e', '#c89258', '#e8c89a'), eye=(0.88, 0.34, 1, '#a07848'))
    B = F.B; rng = np.random.RandomState(25)
    F.marks += [m_spot(B, u, t, .40, '#462812') for u, t in zip(rng.uniform(.10, .90, 18), rng.uniform(.10, .80, 18))]
    F.fins += [caudal(B, 'round', 3.6, col='#ae7846'),
               dorsal(B, .06, .66, 2.2, 'flat', col='#ae7846', n=18, lean=0.1),
               anal(B, .06, .50, 2.0, 'flat', col='#b68250', n=14, lean=0.1),
               pectoral(B, .80, .70, 3.4, width=0.6, col='#c8945a')]
    F.mouth = (.56, 1.0)
    return tidy(_crawlfish(F), 10)

def black_goby():
    # Gobius niger: stocky dark goby, brown-black mottled darker, a dark spot at the front top of the first dorsal, a tall first dorsal
    # in males, pelvic fins fused into a sucker disc, big eyes set high on the head
    P = [(0, .34, -.34), (.10, .44, -.42), (.30, .76, -.74), (.50, .94, -.92), (.66, 1.0, -.96), (.80, .92, -.88), (.90, .70, -.66), (.96, .44, -.40), (1, .16, -.18)]
    F = Fish('black_goby', 26, 8.4, P, bands('#28241e', '#524e3c', '#888066'), eye=(0.84, 0.24, 2, '#b89a60'))
    B = F.B; rng = np.random.RandomState(26)
    F.marks += [m_spot(B, u, t, .90, -1) for u, t in zip(rng.uniform(.10, .80, 10), rng.uniform(.20, .70, 10))]
    d1 = dorsal(B, .50, .64, 4.4, 'spiny', col='#484438', lean=0.3, n=6)
    d1['band'] = [(lambda X, Y, B=B: (X > .60 * B.L) & (Y > B.top(np.clip(X, 0, B.L)) + 2.2), '#0c0c0a')]
    F.fins += [caudal(B, 'round', 5.0, col='#484438'), d1,
               dorsal(B, .20, .44, 3.2, 'round', col='#484438', n=8),
               anal(B, .20, .40, 2.6, 'round', col='#524e3c', n=7),
               pelvic(B, .66, 2.0, col='#524e3c'),
               pectoral(B, .74, .52, 3.6, width=0.55, col='#68624e')]
    F.mouth = (.50, 1.2)
    return tidy(_crawlfish(F), 10)

def radiated_shanny():
    # Ulvaria subbifurcata: elongated blenny-like prickleback, brown mottled with darker blotches, a dark oval blotch at the front of the
    # long dorsal fin, a dark bar slanting down from the eye, rounded tail
    P = [(0, .34, -.34), (.06, .50, -.50), (.20, .84, -.84), (.42, 1.0, -1.0), (.62, 1.0, -1.0), (.80, .94, -.92), (.90, .76, -.70), (.96, .50, -.44), (1, .20, -.16)]
    F = Fish('radiated_shanny', 32, 6.8, P, bands('#56442e', '#967c58', '#c8b292'), eye=(0.90, 0.34, 1, '#c8a060'))
    B = F.B; rng = np.random.RandomState(27)
    F.marks += [m_spot(B, u, t, 1.0 + .5 * rng.rand(), -1) for u, t in zip(rng.uniform(.06, .86, 12), rng.uniform(.15, .75, 12))]
    F.marks += [m_stripe(B, .88, .93, [(.88, .50), (.93, .95)], .80, '#1c140e')]
    d = dorsal(B, .06, .84, 2.6, 'flat', col='#786246', n=26, lean=0.1)
    d['band'] = [(lambda X, Y, B=B: (X > .70 * B.L) & (X < .80 * B.L), '#120e0e')]
    F.fins += [caudal(B, 'round', 3.8, col='#786246'), d,
               anal(B, .06, .52, 2.2, 'flat', col='#867252', n=16),
               pectoral(B, .84, .60, 2.6, col='#a68e6a')]
    F.mouth = (.50, 1.0)
    return tidy(_crawlfish(F), 10)

SCENE = {
    'red_gurnard': dict(speed=8, fps=8, bob_amount=0.0, move_time=(1, 4), idle_time=(1, 4), crowd_radius=(50, 8)),
    'monkfish': dict(speed=3, fps=5, bob_amount=0.0, move_time=(1, 2), idle_time=(6, 14), crowd_radius=(80, 8)),
    'atlantic_halibut': dict(speed=6, fps=6, bob_amount=0.0, move_time=(1, 3), idle_time=(4, 10), crowd_radius=(90, 8)),
    'thornback_ray': dict(speed=6, fps=5, bob_amount=0.0, move_time=(2, 5), idle_time=(3, 8), crowd_radius=(75, 8)),
    'sea_raven': dict(speed=5, fps=6, bob_amount=0.0, move_time=(0.5, 2), idle_time=(3, 8), crowd_radius=(55, 8)),
    'shorthorn_sculpin': dict(speed=5, fps=6, bob_amount=0.0, move_time=(0.5, 2), idle_time=(3, 8), crowd_radius=(50, 8)),
    'montagus_sea_snail': dict(speed=5, fps=7, bob_amount=0.0, move_time=(0.5, 2), idle_time=(2, 6), crowd_radius=(35, 8)),
    'black_goby': dict(speed=7, fps=7, bob_amount=0.0, move_time=(0.5, 2), idle_time=(2, 6), crowd_radius=(40, 8)),
    'radiated_shanny': dict(speed=7, fps=7, bob_amount=0.5, move_time=(1, 3), idle_time=(2, 6), crowd_radius=(45, 8)),
}
