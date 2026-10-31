"""Forest Stream batch 2 - minnows, suckers, sunfish, bass, percids, pike, shad, lamprey.
Redesigned Nov 2026: 100% unique biological profiles (P per species), clean cel-shading (PILOT_DITH=0.0),
soft sel-out outlines (0.28-0.38) and vibrant stream colors.
"""
import numpy as np
import pal; pal.use('fs')
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from pal import ramp, FAM, fc
from v3h import m_hline, scatter, fin_spots
from fs1 import low
from sp1 import bands, np_r

ALL = ['central_stoneroller', 'bluehead_chub', 'creek_chub', 'fallfish', 'northern_hog_sucker', 'white_sucker', 'river_redhorse', 'longear_sunfish',
       'rock_bass', 'smallmouth_bass', 'logperch', 'walleye', 'sauger', 'muskellunge', 'american_shad', 'american_brook_lamprey']

def make_bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.84, 0.84)):
    return [(b1[0], b1[1], back), (b2[0], b2[1], flank), (1.01, 1.01, belly)]

def central_stoneroller():
    # 1. Central Stoneroller: chunky bottom algae scraper, downturned snout, hard cartilaginous jaw, black & orange fin bands
    P = [(0, .36, -.36), (.1, .48, -.46), (.28, .82, -.80), (.48, 1.0, -.94), (.66, .98, -.92), (.80, .86, -.80), (.90, .64, -.54), (.96, .38, -.26), (1, .16, -.06)]
    back = ['#1e2410', '#343e1c', '#54642e', '#7c9246', '#b8cc84', '#e6f0c8']
    flank = ['#281e12', '#443420', '#6c5436', '#987850', '#caa87e', '#f0dcbe']
    belly = ['#22221a', '#3a3a2e', '#585848', '#80806c', '#bebeae', '#ecece0']
    F = Fish('central_stoneroller', 30, 10.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=20, eye=(0.82, 0.36, 2, '#d4b050'))
    B = F.B
    # Scattered dark scales
    F.marks += [m_spot(B, u, t, 0.85, '#24160c') for u, t in scatter(7, .12, .78, .22, .62, seed=0.15, gap=0.09)]
    # Breeding fins: dorsal & anal crossed by rust-orange and black bands
    d = dorsal(B, .42, .60, 5.4, 'tri', col='#987850', lean=0.5, sig=True)
    d['band'] = [(lambda X, Y, B=B: (Y > B.top(X) + 1.6) & (Y < B.top(X) + 3.0), '#c64a30'),
                 (lambda X, Y, B=B: (Y > B.top(X) + 3.0) & (Y < B.top(X) + 4.2), '#141208')]
    a = anal(B, .18, .34, 3.8, 'tri', col='#987850', sig=True)
    a['band'] = [(lambda X, Y, B=B: (Y < B.bot(X) - 1.4) & (Y > B.bot(X) - 2.8), '#c64a30')]
    F.fins += [caudal(B, 'fork', 8.2, col='#987850'), d, a,
               pelvic(B, .5, 3.4, col='#bebeae'), pectoral(B, .78, .66, 4.2, col='#bebeae')]
    return F

def bluehead_chub():
    # 2. Bluehead Chub: massive swollen turquoise cranial crest/hump, stout body, soft rose lower flank, large mouth
    P = [(0, .34, -.34), (.1, .46, -.44), (.28, .82, -.80), (.48, 1.0, -.94), (.65, 1.0, -.94), (.78, .94, -.84), (.88, .74, -.58), (.96, .44, -.30), (1, .14, -.12)]
    back = ['#1a2412', '#2c3e1e', '#466032', '#688e4c', '#a8caa0', '#def0dc']
    flank = ['#1e261e', '#324032', '#4e604e', '#748c74', '#b2cab2', '#e4eee4']
    belly = ['#222420', '#3a3e38', '#585e56', '#80887e', '#bebeae', '#eceee6']
    F = Fish('bluehead_chub', 32, 11.8, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=18, eye=(0.82, 0.36, 2, '#d4ae50'))
    B = F.B
    # Distinctive swollen blue-turquoise nuptial head crest
    turq_head = ['#042828', '#084846', '#0e6e6a', '#149c96', '#68d4ce', '#c6f2ee']
    F.patches.append((lambda X, Y, U, T: (U > .74) & (T < .60), turq_head))
    # Soft rose wash on lower flank
    rose = ['#44101a', '#6c1c2c', '#9c2a40', '#cc425c', '#f0869e', '#fcdce4']
    F.patches.append((lambda X, Y, U, T: (T > .62) & (U > .26) & (U < .76), rose))
    F.marks += [m_spot(B, .03, .50, 1.3, '#1c2214')]
    F.fins += [caudal(B, 'fork', 8.2, col='#688e4c'), dorsal(B, .40, .58, 5.0, 'tri', col='#688e4c', lean=0.5),
               anal(B, .18, .32, 3.6, 'tri', col='#688e4c'), pelvic(B, .5, 3.4, col='#bebeae'),
               pectoral(B, .78, .66, 4.2, col='#bebeae')]
    return F

def creek_chub():
    # 3. Creek Chub: predatory pointed head, large mouth reaching under eye, bold black dorsal base spot, dusky lateral stripe
    P = [(0, .32, -.32), (.1, .44, -.42), (.28, .80, -.78), (.48, .98, -.94), (.65, .98, -.94), (.78, .88, -.82), (.90, .66, -.58), (.97, .36, -.30), (1, .10, -.12)]
    back = ['#142618', '#24422c', '#3a6646', '#589466', '#9ecab0', '#dcf0e4']
    flank = ['#18261e', '#2a4034', '#426454', '#64927e', '#a8cebe', '#e2f0e8']
    belly = ['#202220', '#363a36', '#525852', '#788078', '#b8c0b8', '#eaecea']
    F = Fish('creek_chub', 34, 11.4, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=18, eye=(0.82, 0.38, 2, '#d0b868'))
    B = F.B
    # Dusky lateral stripe ending in caudal spot
    F.marks += [m_stripe(B, .06, .90, [(0, .50), (.90, .46)], 1.8, '#18241c'), m_spot(B, .04, .50, 1.4, '#101410')]
    # Black spot at front base of dorsal
    d = dorsal(B, .40, .58, 5.0, 'tri', col='#64927e', lean=0.5)
    d['band'] = [(lambda X, Y, B=B: (X > .55 * B.L) & (Y < B.top(X) + 2.4), '#101410')]
    F.fins += [caudal(B, 'fork', 8.2, col='#64927e'), d, anal(B, .18, .32, 3.6, 'tri', col='#64927e'),
               pelvic(B, .5, 3.4, col='#b8c0b8'), pectoral(B, .78, .66, 4.2, col='#b8c0b8')]
    return F

def fallfish():
    # 4. Fallfish: giant native minnow, sleek athletic body, glistening silver-emerald, dark scale crescents, large forked tail
    P = [(0, .32, -.32), (.1, .44, -.42), (.28, .80, -.78), (.46, .98, -.94), (.64, .98, -.94), (.78, .86, -.82), (.90, .64, -.54), (.97, .34, -.26), (1, .08, -.10)]
    back = ['#12261a', '#224430', '#386a4c', '#56986e', '#96ceb0', '#d8f2e4']
    flank = ['#142824', '#244840', '#3c6e64', '#5e9c90', '#9ecfc4', '#dcf2ee']
    belly = ['#202422', '#363c3a', '#545c58', '#7c8682', '#bec8c4', '#edf2f0']
    F = Fish('fallfish', 40, 13.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=14, eye=(0.84, 0.38, 3, '#d4c898'))
    B = F.B
    # Distinct scale crescents along upper flank
    for k, y in enumerate((3.6, 1.2)):
        def f(x, yy, uu, tt, y=y, k=k): return (uu > .10) & (uu < .80) & (np.abs(yy - y) <= 0.5) & (((x + 2.4 * k) % 4.8) < 2.0)
        F.marks.append((f, '#244432'))
    F.fins += [caudal(B, 'fork', 9.6, col='#5e9c90'), dorsal(B, .42, .58, 5.6, 'tri', col='#5e9c90', lean=0.5),
               anal(B, .18, .32, 4.0, 'tri', col='#5e9c90'), pelvic(B, .5, 3.6, col='#bec8c4'),
               pectoral(B, .78, .66, 4.4, col='#bec8c4')]
    return F

def northern_hog_sucker():
    # 5. Northern Hog Sucker: bizarre flat wedge head with concave crown, tapering slender tail, 4 bold dark oblique saddles, huge fan pectorals
    P = [(0, .34, -.34), (.1, .46, -.42), (.28, .80, -.74), (.48, .98, -.84), (.66, .96, -.88), (.78, .78, -.90), (.88, .60, -.82), (.96, .38, -.62), (1, .12, -.46)]
    back = ['#1e2010', '#34381e', '#545c32', '#7a8648', '#b6c282', '#e6eed0']
    flank = ['#242416', '#3e3e26', '#626240', '#8c8c5c', '#c4c494', '#f0f0d4']
    belly = ['#22221c', '#383830', '#545448', '#7c7c6e', '#bcbaa8', '#ecece0']
    F = Fish('northern_hog_sucker', 34, 11.2, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=14, eye=(0.80, 0.26, 2, '#caa650'))
    B = F.B
    # 4 bold dark oblique saddles
    F.marks += [m_bar(B, u, 2.6, 0, .72, '#161a0a', lean=0.8) for u in (.14, .34, .54, .72)]
    F.fins += [caudal(B, 'fork', 7.8, col='#7a8648'), dorsal(B, .40, .58, 5.0, 'tri', col='#7a8648', lean=0.5),
               anal(B, .18, .32, 3.6, 'tri', col='#8c8c5c'), pelvic(B, .5, 3.4, col='#bcbaa8'),
               pectoral(B, .74, .74, 6.4, width=0.75, col='#8c8c5c')]
    return F

def white_sucker():
    # 6. White Sucker: long cylindrical sucker, thick lips under snout, dark lateral band over breeding rose stripe
    P = [(0, .32, -.32), (.1, .44, -.40), (.28, .80, -.76), (.48, .98, -.90), (.66, .98, -.90), (.80, .84, -.80), (.90, .60, -.60), (.97, .32, -.38), (1, .12, -.24)]
    back = ['#182012', '#2a3620', '#445634', '#668050', '#a4c08e', '#dcead0']
    flank = ['#1c201a', '#303830', '#4c564c', '#727e72', '#b0bcb0', '#e4ece4']
    belly = ['#202220', '#363a36', '#525852', '#788278', '#b8c2b8', '#e8eee8']
    F = Fish('white_sucker', 40, 11.4, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=14, eye=(0.82, 0.34, 2, '#c8c090'))
    B = F.B
    # Dark lateral band riding over rose breeding stripe
    F.marks += [m_stripe(B, .04, .90, .46, 1.8, '#1e2418'), m_stripe(B, .10, .86, .62, 1.2, '#c4576d')]
    F.fins += [caudal(B, 'fork', 8.2, col='#668050'), dorsal(B, .44, .60, 5.4, 'tri', col='#668050', lean=0.5),
               anal(B, .18, .32, 3.6, 'tri', col='#b8c2b8'), pelvic(B, .5, 3.4, col='#b8c2b8'),
               pectoral(B, .78, .66, 4.4, col='#b8c2b8')]
    return F

def river_redhorse():
    # 7. River Redhorse: big heavy sucker, deep arched back, glowing brick-red dorsal, anal and tail, golden scales
    P = [(0, .34, -.34), (.1, .48, -.44), (.28, .86, -.78), (.48, 1.04, -.92), (.66, 1.0, -.92), (.80, .86, -.80), (.90, .60, -.58), (.97, .32, -.38), (1, .12, -.24)]
    back = ['#241a10', '#402e1c', '#664a2e', '#946c44', '#cca072', '#f2deb8']
    flank = ['#281e14', '#443422', '#6c5438', '#9c7850', '#d2ac80', '#f4e0c4']
    belly = ['#24221c', '#3c3a30', '#5a5648', '#827c6c', '#bebaa8', '#eeeae0']
    F = Fish('river_redhorse', 44, 15.2, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=12, eye=(0.82, 0.36, 3, '#d8ac44'))
    B = F.B; b_red = '#c63428'
    for k, y in enumerate((3.2, 0.4)):
        def f(x, yy, uu, tt, y=y, k=k): return (uu > .10) & (uu < .80) & (np.abs(yy - y) <= 0.5) & (((x + 2.2 * k) % 4.4) < 2.0)
        F.marks.append((f, '#44301c'))
    F.fins += [caudal(B, 'fork', 10.2, col=b_red, sig=True), dorsal(B, .42, .62, 6.6, 'tri', col=b_red, sig=True, lean=0.5, n=11),
               anal(B, .16, .30, 4.6, 'tri', col=b_red, sig=True), pelvic(B, .5, 4.0, col='#d86c52', sig=True),
               pectoral(B, .78, .70, 5.0, col='#9c7850')]
    return F

def longear_sunfish():
    # 8. Longear Sunfish: deep compressed disc, very long upward-pointing black ear flap with pale rim, neon turquoise cheek lines, orange breast
    P = [(0, .32, -.32), (.1, .50, -.48), (.26, .88, -.84), (.44, 1.04, -.98), (.60, 1.02, -.96), (.74, .92, -.84), (.84, .74, -.62), (.92, .46, -.38), (.97, .22, -.22), (1, .04, -.12)]
    back = ['#12281a', '#224630', '#386c4a', '#56986c', '#98d2ac', '#daf2e2']
    flank = ['#142c22', '#244c3c', '#3c7460', '#5ca288', '#9ed6be', '#def4e8']
    belly = ['#421406', '#6e240c', '#a23816', '#dc5624', '#f68e64', '#fcdec8']
    F = Fish('longear_sunfish', 26, 16.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.68, 0.68)), tilt=15, eye=(0.81, 0.34, 2, '#d4281c'))
    B = F.B; turq = '#0da8a4'; o_red = '#dc5624'
    # Turquoise wavy cheek lines
    F.marks += [m_stripe(B, .82, .96, [(.82, .54), (.96, .48)], 1.0, turq),
                m_stripe(B, .80, .94, [(.80, .66), (.94, .60)], 1.0, turq)]
    # Orange flecks along side
    F.marks += [m_spot(B, u, t, 0.85, o_red) for u, t in ((.30, .32), (.46, .30), (.38, .50), (.24, .46), (.54, .48))]
    # Long black opercular ear flap with pale rim
    F.marks += [m_stripe(B, .60, .78, [(.60, .38), (.78, .36)], 2.2, '#f0eae4'),
                m_stripe(B, .61, .78, [(.61, .38), (.78, .36)], 1.4, '#0c120a')]
    F.fins += [caudal(B, 'emarg', 6.6, col='#56986c'), dorsal(B, .16, .72, 4.8, 'round', col='#56986c', lean=0.2, n=16),
               anal(B, .12, .40, 4.2, 'round', col=o_red, sig=True), pelvic(B, .62, 3.6, col=o_red, sig=True),
               pectoral(B, .72, .58, 4.4, col='#56986c')]
    return F

def rock_bass():
    # 9. Rock Bass: thick heavy-bodied panfish, huge burning red eye ("goggle-eye"), rows of dark spots, large rounded soft fins
    P = [(0, .34, -.34), (.1, .50, -.48), (.26, .84, -.82), (.44, 1.0, -.98), (.60, 1.0, -.96), (.74, .92, -.86), (.84, .76, -.70), (.92, .50, -.52), (.97, .26, -.38), (1, .08, -.28)]
    back = ['#1a200e', '#2c361a', '#44522a', '#64783e', '#a0b67a', '#dde8c6']
    flank = ['#1e2412', '#323c20', '#4c5c32', '#6e844a', '#aabfa4', '#e2eed2']
    belly = ['#22221c', '#383a30', '#54584a', '#78806e', '#b8c0ae', '#eaece2']
    F = Fish('rock_bass', 30, 15.0, P, make_bands(back, flank, belly, (0.40, 0.44), (0.88, 0.88)), tilt=15, eye=(0.82, 0.36, 3, '#e81c12'))
    B = F.B
    # Rows of dark spots along scale lines
    for k, y in enumerate((1.4, -2.4)):
        def f(x, yy, uu, tt, y=y, k=k): return (uu > .10) & (uu < .72) & (np.abs(yy - y) <= 0.5) & (((x + 2.0 * k) % 4.0) < 2.0)
        F.marks.append((f, '#243016'))
    F.marks += [m_spot(B, .74, .40, 1.2, '#101408')]
    F.fins += [caudal(B, 'emarg', 7.4, col='#64783e'), dorsal(B, .14, .72, 5.8, 'round', col='#64783e', lean=0.2, n=16),
               anal(B, .12, .40, 5.2, 'round', col='#64783e'), pelvic(B, .62, 4.0, col='#a0b67a'),
               pectoral(B, .74, .58, 4.6, col='#a0b67a')]
    return F

def smallmouth_bass():
    # 10. Smallmouth Bass: athletic bronze torpedo, reddish-orange eye with 3 cheek bars, faint tiger bars, notched dorsal
    P = [(0, .34, -.34), (.1, .46, -.44), (.3, .82, -.80), (.48, .98, -.96), (.64, 1.0, -.98), (.78, .90, -.92), (.90, .66, -.74), (.97, .36, -.50), (1, .14, -.34)]
    back = ['#221c0e', '#3a301a', '#5c4e2c', '#867242', '#bca674', '#eeddb4']
    flank = ['#282012', '#443820', '#6c5a36', '#9a8252', '#d0bc8e', '#f4e8cc']
    belly = ['#24221c', '#3c3a30', '#5a5648', '#827e70', '#bebcb0', '#ecece4']
    F = Fish('smallmouth_bass', 44, 14.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=12, eye=(0.85, 0.36, 3, '#e25818'))
    B = F.B
    # 6 faint vertical tiger bars
    F.marks += [m_bar(B, u, 2.2, .06, .76, '#3a301a') for u in np_r(.12, .66, 6)]
    # 3 dark bars radiating back from eye
    F.marks += [m_stripe(B, .86, .98, [(.86, t + .04), (.98, t)], 1.2, '#24140c') for t in (.42, .56, .70)]
    F.fins += [caudal(B, 'emarg', 9.4, col='#867242'),
               dorsal(B, .44, .66, 5.4, 'spiny', col='#867242', lean=0.2, n=10),
               dorsal(B, .20, .44, 5.8, 'round', col='#867242', lean=0.3, n=10),
               anal(B, .14, .32, 5.0, 'round', col='#867242'), pelvic(B, .6, 4.4, col='#bebcb0'),
               pectoral(B, .76, .58, 5.0, col='#bebcb0')]
    return F

def logperch():
    # 11. Logperch: giant darter, bulbous overhanging conical pig-snout, tiger bars alternating long & short, orange dorsal band
    P = [(0, .32, -.32), (.1, .42, -.40), (.28, .76, -.72), (.48, .96, -.88), (.66, 1.0, -.92), (.82, .88, -.82), (.92, .64, -.58), (.97, .38, -.32), (1, .18, -.08)]
    back = ['#1e2212', '#343c20', '#526034', '#788a4c', '#b4c48a', '#e4eed0']
    flank = ['#222416', '#3c3e28', '#5e6040', '#888c60', '#c2c498', '#eeeeda']
    belly = ['#22221c', '#383830', '#545448', '#7c7c6e', '#bcbaa8', '#ecece0']
    F = Fish('logperch', 34, 9.2, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=14, eye=(0.82, 0.36, 2, '#d0aa50'))
    B = F.B
    # Tiger bars alternating long and short
    F.marks += [m_bar(B, u, 2.0, 0, (.86 if k % 2 == 0 else .50), '#181e0e') for k, u in enumerate(np_r(.08, .80, 9))]
    d1 = dorsal(B, .50, .70, 3.6, 'spiny', col='#788a4c', lean=0.3, n=10)
    d1['band'] = [(lambda X, Y, B=B: Y > B.top(X) + 2.0, '#c65b4c')]
    F.fins += [caudal(B, 'emarg', 6.4, col='#788a4c'), d1, dorsal(B, .24, .46, 3.6, 'round', col='#788a4c', n=9),
               anal(B, .2, .34, 3.0, 'round', col='#bcbaa8'), pelvic(B, .6, 3.0, col='#bcbaa8'),
               pectoral(B, .76, .50, 4.6, width=0.55, col='#bcbaa8')]
    return F

def walleye():
    # 12. Walleye: elongate apex percid, opaque milky reflective glassy eye, black blotch at rear of spiny dorsal, WHITE TIP on lower tail
    P = [(0, .32, -.32), (.1, .44, -.40), (.28, .78, -.76), (.48, .98, -.94), (.66, 1.0, -.94), (.80, .88, -.84), (.90, .64, -.60), (.97, .34, -.34), (1, .10, -.14)]
    back = ['#1a2210', '#2e3c1e', '#4a5e30', '#6e8a48', '#a8c284', '#e0ecc8']
    flank = ['#202416', '#383e26', '#58623e', '#7e8c5c', '#b8c698', '#e8f0d8']
    belly = ['#202220', '#363a36', '#525652', '#767c76', '#b4bab4', '#e6eae6']
    F = Fish('walleye', 50, 12.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=10, eye=(0.86, 0.36, 3, '#f4f6e8'))
    B = F.B
    # 5 dark saddles
    F.marks += [m_bar(B, u, 3.0, 0, .54, '#18200e', lean=0.4) for u in np_r(.10, .72, 5)]
    # Spiny dorsal with black rear blotch
    d1 = dorsal(B, .48, .68, 5.4, 'spiny', col='#6e8a48', lean=0.3, n=10)
    d1['band'] = [(lambda X, Y, B=B: (X < .52 * B.L) & (Y < B.top(X) + 2.6), '#101408')]
    # Caudal with signature white tip on lower lobe
    t = caudal(B, 'fork', 10.0, col='#6e8a48', sig=True)
    t['band'] = [(lambda X, Y, B=B: (X < -5.0) & (Y < (B.top(0) + B.bot(0)) / 2 - 2.8), '#f8faee')]
    F.fins += [t, d1, dorsal(B, .24, .44, 4.8, 'round', col='#6e8a48', n=9),
               anal(B, .16, .30, 4.0, 'tri', col='#b4bab4'), pelvic(B, .6, 4.0, col='#b4bab4'),
               pectoral(B, .78, .56, 4.6, col='#b4bab4')]
    return F

def sauger():
    # 13. Sauger: sandy-bronze cousin of walleye, 4 blotchy dark saddles, spotted spiny dorsal, no white tail tip, glassy eye
    P = [(0, .30, -.30), (.1, .42, -.38), (.28, .76, -.72), (.48, .96, -.90), (.66, .98, -.92), (.80, .86, -.82), (.90, .62, -.58), (.97, .32, -.32), (1, .08, -.12)]
    back = ['#221e14', '#3c3424', '#5e523a', '#867654', '#baa884', '#ece0c8']
    flank = ['#262218', '#403a2a', '#645a44', '#8e8062', '#c2b698', '#eee6d4']
    belly = ['#22201c', '#3a3832', '#56544c', '#7e7c72', '#babbb0', '#ecece4']
    F = Fish('sauger', 46, 11.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=10, eye=(0.86, 0.36, 3, '#f2eed8'))
    B = F.B
    # 4 blotchy dark saddles
    F.marks += [m_bar(B, u, 3.6, 0, .62, '#1e160e', lean=0.6) for u in (.14, .34, .54, .72)]
    # Rows of black spots on spiny dorsal
    d1 = dorsal(B, .48, .68, 5.0, 'spiny', col='#867654', lean=0.3, n=10)
    d1['band'] = [fin_spots([(.52 * B.L, B.top(.52 * B.L) + 2.0), (.58 * B.L, B.top(.58 * B.L) + 3.2),
                             (.63 * B.L, B.top(.63 * B.L) + 1.8), (.55 * B.L - 1.0, B.top(.55 * B.L) + 4.2)], 0.7, '#181008')]
    F.fins += [caudal(B, 'fork', 9.4, col='#867654'), d1, dorsal(B, .24, .44, 4.4, 'round', col='#867654', n=9),
               anal(B, .16, .30, 3.8, 'tri', col='#babbb0'), pelvic(B, .6, 3.8, col='#babbb0'),
               pectoral(B, .78, .56, 4.4, col='#babbb0')]
    return F

def muskellunge():
    # 14. Muskellunge: apex predator, long duckbill snout with canine teeth, crossbow rear-set fins, vertical tiger bars, bronze spotted fins
    P = [(0, .36, -.36), (.08, .50, -.48), (.24, .82, -.80), (.44, .98, -.96), (.62, 1.0, -.98), (.76, .94, -.92), (.86, .70, -.68), (.94, .46, -.46), (1, .24, -.30)]
    back = ['#162a1c', '#264a32', '#3e724e', '#5e9e6e', '#a2d6b2', '#def2e6']
    flank = ['#1a2e22', '#2a4e3a', '#44785c', '#66a682', '#a8dcc0', '#e2f4ea']
    belly = ['#202422', '#363e3a', '#545e5a', '#7a8682', '#b8c4c0', '#e8f0ec']
    F = Fish('muskellunge', 64, 11.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.84, 0.84)), tilt=8, eye=(0.86, 0.34, 3, '#d8c268'))
    B = F.B
    # 7 dark vertical tiger bars
    F.marks += [m_bar(B, u, 2.4, .04, .76, '#182c1e', lean=0.3) for u in np_r(.10, .74, 7)]
    fcol = '#b6684e'
    tail = caudal(B, 'fork', 11.0, col=fcol, sig=True)
    tail['band'] = [fin_spots([(-3.0, 1.8), (-5.4, -2.0), (-7.4, 3.6), (-7.6, -3.8), (-4.0, -4.6)], 0.8, '#34160e')]
    df = dorsal(B, .06, .20, 6.0, 'round', col=fcol, n=9, sig=True)
    df['band'] = [fin_spots([(.10 * B.L, B.top(.10 * B.L) + 2.6), (.15 * B.L, B.top(.15 * B.L) + 4.2)], 0.8, '#34160e')]
    af = anal(B, .04, .18, 5.6, 'round', col=fcol, n=9, sig=True)
    af['band'] = [fin_spots([(.10 * B.L, B.bot(.10 * B.L) - 2.8)], 0.8, '#34160e')]
    F.fins += [tail, df, af, pelvic(B, .4, 4.4, col=fcol, sig=True), pectoral(B, .82, .70, 5.0, col='#b8c4c0')]
    return F

def american_shad():
    # 15. American Shad: deep compressed herring, saw-edged belly, deeply forked tail, bold black shoulder spot + row of smaller spots
    P = [(0, .30, -.30), (.1, .44, -.42), (.28, .82, -.82), (.46, 1.0, -1.02), (.62, 1.0, -.98), (.76, .90, -.86), (.88, .64, -.58), (.96, .34, -.28), (1, .10, -.08)]
    back = ['#122824', '#204640', '#346c64', '#52968c', '#92ccc2', '#d6f0ea']
    flank = ['#142a26', '#244842', '#3a7068', '#589c92', '#9accc4', '#daf2ec']
    belly = ['#202422', '#363c3a', '#525a58', '#788480', '#b6c2be', '#e6eeec']
    F = Fish('american_shad', 42, 16.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=12, eye=(0.86, 0.42, 3, '#d8d8c4'))
    B = F.B
    # Bold black shoulder spot followed by row of 4 smaller spots
    F.marks += [m_spot(B, .74, .32, 1.6, '#0c1816')]
    F.marks += [m_spot(B, u, .34, 0.9, '#182624') for u in np_r(.42, .64, 4)]
    F.fins += [caudal(B, 'deepfork', 11.0, col='#52968c'), dorsal(B, .44, .56, 4.6, 'tri', col='#52968c', lean=0.5),
               anal(B, .14, .34, 3.4, 'low', col='#b6c2be', n=10), pelvic(B, .5, 3.0, col='#b6c2be'),
               pectoral(B, .80, .66, 4.4, col='#b6c2be')]
    return F

def american_brook_lamprey():
    # 16. American Brook Lamprey: jawless primitive eel, round suction disc, 7 small gill pores behind eye, continuous low dorsal & caudal
    P = [(0, .10, -.10), (.06, .42, -.42), (.20, .80, -.80), (.40, .98, -.98), (.60, 1.0, -1.0), (.80, .96, -.96), (.92, .84, -.80), (.98, .60, -.50), (1, .30, -.20)]
    back = ['#1c201c', '#303630', '#4c544c', '#707c70', '#aec0ae', '#e2eee2']
    flank = ['#202420', '#363c36', '#545c54', '#788478', '#b4c2b4', '#e6eee6']
    belly = ['#222422', '#383c38', '#565c56', '#7c847c', '#b8c2b8', '#e8eee8']
    F = Fish('american_brook_lamprey', 40, 5.4, P, make_bands(back, flank, belly, (0.40, 0.44), (0.84, 0.84)), tilt=8, eye=(0.90, 0.34, 1, '#b4ac88'))
    B = F.B
    # Row of 7 circular gill pores behind eye
    F.marks += [m_spot(B, u, .50, .5, '#181c18') for u in np_r(.70, .86, 7)]
    # Continuous low dorsal fins and rounded tail
    tail = dorsal(B, .0, .24, 2.0, 'round', col='#707c70', n=10)
    tail2 = anal(B, .0, .16, 1.6, 'round', col='#707c70', n=8)
    d2 = dorsal(B, .30, .46, 1.8, 'round', col='#707c70', n=8)
    F.fins += [caudal(B, 'round', 3.0, col='#707c70'), tail, tail2, d2]
    return F

SCENE = {
    'central_stoneroller': dict(band=(180, 256), speed=18, fps=9, crowd=55, rest=(0.8, 2.5)),
    'bluehead_chub': dict(band=(80, 230), speed=22, fps=9, crowd=60),
    'creek_chub': dict(band=(60, 220), speed=24, fps=9, crowd=65),
    'fallfish': dict(band=(30, 200), speed=26, fps=9, crowd=80),
    'northern_hog_sucker': dict(band=(200, 258), speed=14, fps=8, crowd=70, rest=(1.5, 4.0)),
    'white_sucker': dict(band=(180, 256), speed=16, fps=8, crowd=75, rest=(1.0, 3.0)),
    'river_redhorse': dict(band=(170, 256), speed=16, fps=8, crowd=95, rest=(1.0, 3.0)),
    'longear_sunfish': dict(band=(80, 220), speed=16, fps=8, crowd=60),
    'rock_bass': dict(band=(130, 240), speed=16, fps=8, crowd=65, rest=(1.0, 3.0)),
    'smallmouth_bass': dict(band=(60, 230), speed=24, fps=8, crowd=95),
    'logperch': dict(band=(196, 258), speed=16, fps=9, crowd=55, rest=(1.2, 3.5)),
    'walleye': dict(band=(120, 250), speed=20, fps=8, crowd=110, rest=(1.0, 3.0)),
    'sauger': dict(band=(140, 254), speed=18, fps=8, crowd=105, rest=(1.0, 3.0)),
    'muskellunge': dict(band=(20, 200), speed=16, fps=7, crowd=140, rest=(2.0, 5.0)),
    'american_shad': dict(band=(20, 180), speed=30, fps=9, crowd=90),
    'american_brook_lamprey': dict(band=(220, 258), speed=10, fps=8, crowd=45, rest=(2.0, 5.0)),
}
