"""Bayou batch 2 - sunfishes, crappie, bass, drum, buffalo, catfish, bowfin, shad, gars and paddlefish; defined from species names only.
v5 Cel-Shading Redesign: Unique silhouettes per species (no SUN/GAR archetypes), zero dithering (PILOT_DITH=0.0),
clean cel-shaded palettes with distinct markings, high contrast against tea-dark olive bayou water."""
import numpy as np
import pal; pal.use('by')
from swim import Fish, tooth, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from pal import ramp
from v3h import scatter, fin_spots

ALL = ['bluegill', 'redear_sunfish', 'warmouth', 'white_crappie', 'largemouth_bass', 'freshwater_drum', 'bigmouth_buffalo', 'threadfin_shad',
       'channel_catfish', 'flathead_catfish', 'bowfin', 'spotted_gar', 'longnose_gar', 'alligator_gar', 'paddlefish']

def make_bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.84, 0.84)):
    return [(b1[0], b1[1], back), (b2[0], b2[1], flank), (1.01, 1.01, belly)]

def np_r(a, b, n):
    return np.linspace(a, b, n)

def bluegill():
    # 1. Bluegill: Lepomis macrochirus - deep round sunfish, olive-green, 6 vertical bars, plain black ear flap, purple-blue cheek, orange breast
    P = [
        (0.00, .34, -.34),
        (0.12, .52, -.50),
        (0.26, .86, -.84),
        (0.44, 1.0, -.98),
        (0.60, 1.0, -.96),
        (0.74, .92, -.84),
        (0.85, .72, -.62),
        (0.93, .46, -.38),
        (0.97, .24, -.24),
        (1.00, .06, -.14)
    ]
    back  = ['#1e2a1c', '#344630', '#4e6648', '#6e8e66', '#98bc8e', '#c8e4be']
    flank = ['#263222', '#3e5038', '#5a7452', '#7e9e74', '#a8c89c', '#d6eed0']
    belly = ['#382c16', '#5c4824', '#8a6e38', '#be984e', '#e8be6c', '#fae29c'] # Warm orange-yellow breast
    F = Fish('bluegill', 30, 18.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.78, 0.80)), tilt=15, eye=(0.81, 0.36, 2, '#c44826'))
    B = F.B
    # 6 dusky vertical bars
    for u in np_r(.12, .64, 6):
        F.marks += [m_bar(B, u, 2.2, .04, .84, -1)]
    # Purple-blue sheen on cheek
    F.marks += [m_region(B, .78, .94, .48, .78, '#5460a8')]
    # Plain black ear flap (opercular spot)
    F.marks += [m_spot(B, .73, .36, 1.4, '#0c0e0a')]
    # Fins: soft dorsal has dark blotch at rear base
    c = caudal(B, 'emarg', 6.8, col='#7e9e74')
    d = dorsal(B, .16, .72, 4.8, 'round', col='#7e9e74', lean=0.2, n=16)
    d['band'] = [(lambda X, Y, B=B: (X > .16 * B.L) & (X < .30 * B.L) & (Y < B.top(np.clip(X, 0, B.L)) + 2.8), '#121610')]
    a = anal(B, .12, .40, 4.2, 'round', col='#7e9e74')
    pel = pelvic(B, .62, 3.6, col='#a8c89c')
    pec = pectoral(B, .72, .58, 4.4, width=0.45, col='#be984e')
    F.fins += [c, d, a, pel, pec]
    F.gill = (.74, .20, .85, 1.5)
    F.mouth = (.50, 1.2)
    return F

def redear_sunfish():
    # 2. Redear Sunfish: Lepomis microlophus - deep sunfish, olive-gold, black ear flap with bright red-orange rim, long pointed pectorals
    P = [
        (0.00, .34, -.34),
        (0.12, .52, -.50),
        (0.26, .86, -.84),
        (0.44, 1.0, -.98),
        (0.60, 1.0, -.96),
        (0.74, .92, -.84),
        (0.85, .72, -.62),
        (0.93, .46, -.38),
        (0.97, .24, -.24),
        (1.00, .06, -.14)
    ]
    back  = ['#242614', '#3c4022', '#585e34', '#7c844a', '#a6b066', '#d6e094']
    flank = ['#2c2e1a', '#464a2c', '#686e42', '#90985e', '#bcc482', '#eaf0b0']
    belly = ['#30321e', '#4c5032', '#72764c', '#9ca06c', '#c8cc96', '#f4f6ca']
    F = Fish('redear_sunfish', 32, 18.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=15, eye=(0.81, 0.36, 2, '#d49842'))
    B = F.B
    # Peppered spots & faint bars
    rng = np.random.RandomState(12)
    for u, t in zip(rng.uniform(.12, .70, 18), rng.uniform(.14, .70, 18)):
        F.marks += [m_spot(B, u, t, 0.50, '#363a1e')]
    for u in (.24, .44, .62):
        F.marks += [m_bar(B, u, 2.0, .06, .70, -1)]
    # Ear flap: bright red-orange outer rim, jet-black inner spot
    F.marks += [m_spot(B, .73, .36, 1.7, '#e6341e'), m_spot(B, .73, .36, 1.0, '#0c0e0a')]
    # Long pointed pectoral fins
    c = caudal(B, 'emarg', 6.8, col='#90985e')
    d = dorsal(B, .16, .72, 4.8, 'round', col='#90985e', lean=0.2, n=16)
    a = anal(B, .12, .40, 4.2, 'round', col='#90985e')
    pel = pelvic(B, .62, 3.6, col='#bcc482')
    pec = pectoral(B, .72, .58, 5.6, width=0.30, col='#c8cc96') # Long and pointed
    F.fins += [c, d, a, pel, pec]
    F.gill = (.74, .20, .85, 1.5)
    F.mouth = (.50, 1.2)
    return F

def warmouth():
    # 3. Warmouth: Lepomis gulosus - thick-bodied big-mouthed, heavily mottled olive-brown, red eye, 3-4 dark red-brown streaks radiating from eye
    P = [
        (0.00, .34, -.34),
        (0.10, .50, -.48),
        (0.26, .84, -.82),
        (0.44, 1.0, -.98),
        (0.60, 1.0, -.96),
        (0.74, .92, -.88),
        (0.84, .76, -.72),
        (0.92, .52, -.54),
        (0.97, .28, -.40),
        (1.00, .10, -.30)
    ]
    back  = ['#241e12', '#3c321e', '#5a4c2e', '#806c42', '#aa925c', '#d8be82']
    flank = ['#2c2418', '#463a28', '#68563c', '#927c56', '#beaa7c', '#eadaae']
    belly = ['#302a1e', '#4c4232', '#70644e', '#9a8c70', '#c4b69c', '#eee4ce']
    F = Fish('warmouth', 30, 15.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=15, eye=(0.82, 0.36, 2, '#e6281a'))
    B = F.B
    # Heavy mottled dark blotches
    rng = np.random.RandomState(5)
    for u, t in zip(rng.uniform(.10, .70, 10), rng.uniform(.15, .75, 10)):
        F.marks += [m_spot(B, u, t, 1.3 + .4 * rng.rand(), '#1e160e')]
    # 3-4 dark red-brown streaks radiating back across cheek from eye
    for k in range(3):
        F.marks += [m_stripe(B, .84, .98, [(.84, .44 + k * .12), (.98, .40 + k * .10)], 0.8, '#8c2e1c')]
    # Mottled fins
    c = caudal(B, 'round', 7.0, col='#927c56')
    d = dorsal(B, .16, .72, 4.8, 'round', col='#927c56', lean=0.2, n=16)
    a = anal(B, .12, .40, 4.2, 'round', col='#927c56')
    for f in (c, d, a):
        f['band'] = [(lambda X, Y: (np.round(X * .9) + np.round(Y * .9)) % 3 == 0, '#2c2014')]
    pel = pelvic(B, .62, 3.6, col='#beaa7c')
    pec = pectoral(B, .72, .58, 4.4, col='#c4b69c')
    F.fins += [c, d, a, pel, pec]
    F.gill = (.76, .20, .85, 1.6)
    F.mouth = (.62, 3.0) # Big mouth
    return F

def white_crappie():
    # 4. White Crappie: Pomoxis annularis - compressed silvery-white, dipped forehead, big upturned mouth, paired vertical bars, large dorsal/anal dotted
    P = [
        (0.00, .32, -.32),
        (0.10, .50, -.50),
        (0.26, .86, -.86),
        (0.44, .98, -1.0),
        (0.60, .96, -.98),
        (0.72, .84, -.88),
        (0.82, .70, -.72),
        (0.90, .56, -.52),
        (0.96, .40, -.32),
        (1.00, .20, -.14)
    ]
    back  = ['#222620', '#383e36', '#545c50', '#768272', '#a0b09c', '#ccdcc8']
    flank = ['#282c28', '#404640', '#606860', '#889288', '#b4c0b4', '#e2eee2']
    belly = ['#2c302c', '#464c46', '#687068', '#929c92', '#c0cac0', '#f0faf0']
    F = Fish('white_crappie', 32, 16.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=14, eye=(0.84, 0.40, 2, '#d0d8cc'))
    B = F.B
    # Paired dusky vertical bars (5 pairs = 10 bars)
    for u in (.18, .34, .50, .64):
        for du in (0, .045):
            F.marks += [m_bar(B, u + du, 0.9, .06, .62, '#1e221c')]
    # Dotted bands on large dorsal and anal
    dots = [(lambda X, Y: (np.round(X * .8) % 2 == 0) & (np.round(Y * .8) % 2 == 0), '#282e26')]
    d = dorsal(B, .16, .42, 6.4, 'round', col='#889288', lean=0.4, n=12)
    d['band'] = dots
    a = anal(B, .12, .44, 6.0, 'round', col='#889288', lean=0.4, n=12)
    a['band'] = dots
    c = caudal(B, 'emarg', 7.4, col='#889288')
    pel = pelvic(B, .60, 3.6, col='#b4c0b4')
    pec = pectoral(B, .74, .58, 4.2, col='#c0cac0')
    F.fins += [c, d, a, pel, pec]
    F.gill = (.76, .20, .85, 1.4)
    F.mouth = (.36, 2.6) # Dipped forehead and upturned mouth
    return F

def largemouth_bass():
    # 5. Largemouth Bass: Micropterus salmoides - big olive-green bass, ragged lateral blotch band, jaw reaching past eye, deeply notched dorsal
    P = [
        (0.00, .34, -.34),
        (0.10, .46, -.44),
        (0.30, .82, -.80),
        (0.48, .98, -.96),
        (0.64, 1.0, -.98),
        (0.78, .90, -.92),
        (0.90, .66, -.74),
        (0.97, .36, -.52),
        (1.00, .14, -.38)
    ]
    back  = ['#1e2616', '#324024', '#4c6238', '#6c8a50', '#94bc72', '#c6ee9c']
    flank = ['#26301e', '#3c4c30', '#5a704a', '#809c6a', '#aacc90', '#d8f6be']
    belly = ['#2c3226', '#444e3e', '#64725e', '#8c9c86', '#b8c8b2', '#eaf4e6']
    F = Fish('largemouth_bass', 54, 17.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=11, eye=(0.86, 0.36, 3, '#c89a38'))
    B = F.B
    # Ragged band of dark blotches along side
    F.marks += [m_stripe(B, .02, .82, [(u, .50 + (.06 if k % 2 else -.04)) for k, u in enumerate(np_r(0, .82, 9))], 2.6, '#182012')]
    for u in np_r(.12, .72, 6):
        F.marks += [m_spot(B, u, .50, 1.6, '#182012')]
    F.marks += [m_stripe(B, .86, .98, .58, 0.8, '#1e2416')]
    # Deeply notched dorsal (spiny in front, separate soft dorsal behind)
    c = caudal(B, 'emarg', 10.0, col='#809c6a')
    d1 = dorsal(B, .46, .70, 5.2, 'spiny', col='#6c8a50', lean=0.2, n=10)
    d2 = dorsal(B, .20, .44, 6.2, 'round', col='#809c6a', lean=0.3, n=10)
    a = anal(B, .14, .32, 5.2, 'round', col='#809c6a')
    pel = pelvic(B, .60, 4.6, col='#aacc90')
    pec = pectoral(B, .76, .58, 5.2, col='#b8c8b2')
    F.fins += [c, d1, d2, a, pel, pec]
    F.gill = (.78, .22, .85, 1.7)
    F.mouth = (.60, 6.0) # Huge jaw reaching past eye
    return F

def freshwater_drum():
    # 6. Freshwater Drum: Aplodinotus grunniens - humpbacked silver-grey, blunt snout low mouth, long soft dorsal, lateral line to pointed-round tail
    P = [
        (0.00, .30, -.30),
        (0.10, .46, -.42),
        (0.30, .84, -.76),
        (0.50, 1.0, -.90),
        (0.66, 1.0, -.92),
        (0.80, .90, -.86),
        (0.90, .70, -.70),
        (0.96, .46, -.50),
        (1.00, .20, -.32)
    ]
    back  = ['#202426', '#363c40', '#525c62', '#74828a', '#9eaeb8', '#cadbe6']
    flank = ['#282c2e', '#40464a', '#60686e', '#86929a', '#b0bec6', '#dce8f0']
    belly = ['#2e3032', '#464a4c', '#686e70', '#90989a', '#bcc4c6', '#eaf0f2']
    F = Fish('freshwater_drum', 48, 18.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=12, eye=(0.86, 0.40, 2, '#d4d8dc'))
    B = F.B
    # Faint scale dashes
    for k, t in enumerate((.20, .32, .44, .56, .68)):
        F.marks += [m_dash(B, .06, .82, t, 0.8, -1, 2.2, 1.0, off=k * 1.1)]
    # Silver-white lateral line running straight out to tail tip
    F.marks += [m_stripe(B, .00, .80, [(0, .46), (.40, .30), (.80, .30)], 0.8, '#ffffff')]
    # Fins: spiny first dorsal, long soft second dorsal, pointed-round tail
    c = caudal(B, 'round', 9.0, col='#86929a')
    d1 = dorsal(B, .58, .74, 6.4, 'spiny', col='#74828a', lean=0.3, n=8)
    d2 = dorsal(B, .06, .58, 4.4, 'flat', col='#86929a', lean=0.3, n=20)
    a = anal(B, .14, .26, 4.4, 'tri', col='#86929a', n=6)
    pel = pelvic(B, .62, 4.2, col='#b0bec6')
    pec = pectoral(B, .78, .58, 5.0, col='#bcc4c6')
    F.fins += [c, d1, d2, a, pel, pec]
    F.gill = (.80, .20, .85, 1.6)
    F.mouth = (.74, 1.6) # Low mouth, blunt snout
    return F

def bigmouth_buffalo():
    # 7. Bigmouth Buffalo: Ictiobus cyprinellus - huge deep-bodied sucker, oblique mouth at snout tip, olive-bronze, sickle-shaped dorsal, forked tail
    P = [
        (0.00, .34, -.34),
        (0.10, .50, -.46),
        (0.28, .86, -.82),
        (0.46, 1.0, -.98),
        (0.62, 1.0, -.98),
        (0.76, .90, -.88),
        (0.86, .74, -.68),
        (0.94, .50, -.40),
        (0.98, .32, -.20),
        (1.00, .20, -.06)
    ]
    back  = ['#222018', '#3a3628', '#58523c', '#7e7656', '#aa9e76', '#d8ca9c']
    flank = ['#2a261c', '#443e2e', '#665e46', '#908664', '#beaf86', '#ede0b4']
    belly = ['#2e2c22', '#484438', '#6e6858', '#989280', '#c4beae', '#f2ece0']
    F = Fish('bigmouth_buffalo', 56, 21.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=11, eye=(0.86, 0.38, 2, '#d4c28c'))
    B = F.B
    # Large scale dashes
    for k, t in enumerate((.18, .30, .42, .54, .66)):
        F.marks += [m_dash(B, .06, .80, t, 1.0, -1, 2.6, 1.2, off=k * 1.3)]
    # Sickle-shaped dorsal (tall at front, low long behind)
    sail = dorsal(B, .16, .60, 8.0, 'sail', col='#7e7656', lean=0.6, n=16)
    c = caudal(B, 'fork', 11.0, col='#7e7656')
    a = anal(B, .12, .24, 5.0, 'tri', col='#908664', n=6)
    pel = pelvic(B, .54, 4.6, col='#aa9e76')
    pec = pectoral(B, .80, .70, 5.4, col='#beaf86')
    F.fins += [c, sail, a, pel, pec]
    F.gill = (.78, .20, .85, 1.8)
    F.mouth = (.24, 3.4) # Oblique mouth at snout tip
    return F

def threadfin_shad():
    # 8. Threadfin Shad: Dorosoma petenense - silvery shad, blue-grey back, dark spot behind gill, long trailing filament from dorsal, bright yellow tail/fins
    P = [
        (0.00, .28, -.28),
        (0.10, .44, -.42),
        (0.28, .82, -.86),
        (0.46, 1.0, -1.0),
        (0.62, 1.0, -.98),
        (0.76, .90, -.84),
        (0.88, .66, -.54),
        (0.95, .42, -.30),
        (1.00, .16, -.08)
    ]
    back  = ['#1e262a', '#324046', '#4c606a', '#6c8694', '#94b2c2', '#c4e2f2']
    flank = ['#262c30', '#3e464c', '#5e6870', '#84929c', '#b0c0cc', '#e0effa']
    belly = ['#2a3034', '#444c52', '#646e76', '#8c98a0', '#b8c4cc', '#eaf2f8']
    F = Fish('threadfin_shad', 30, 12.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=14, eye=(0.86, 0.42, 2, '#d4d8e0'))
    B = F.B
    # Jet-black spot behind gill
    F.marks += [m_spot(B, .74, .30, 1.1, '#10161a')]
    for t in (.24, .36):
        F.marks += [m_stripe(B, .06, .78, t, 0.6, -1)]
    # Bright yellow tail & fins + long filament trailing from dorsal ray!
    yel = '#f4d438'
    c = caudal(B, 'deepfork', 7.6, col=yel, sig=True)
    d = dorsal(B, .44, .56, 3.8, 'tri', col=yel, lean=0.4, n=6, sig=True)
    fil = barbel(B, .45, 0, 6.0, 160, yel) # Long filament
    a = anal(B, .10, .32, 2.4, 'low', col=yel, n=10, sig=True)
    pel = pelvic(B, .50, 2.4, col=yel, sig=True)
    pec = pectoral(B, .80, .66, 3.0, col=yel, sig=True)
    F.fins += [c, d, fil, a, pel, pec]
    F.gill = (.80, .20, .85, 1.3)
    F.mouth = (.40, 1.0)
    return F

def channel_catfish():
    # 9. Channel Catfish: Ictalurus punctatus - slim catfish, blue-grey to olive, small black spots, 4 pairs barbels, deeply forked tail
    P = [
        (0.00, .34, -.34),
        (0.10, .48, -.44),
        (0.30, .86, -.80),
        (0.50, 1.0, -.94),
        (0.68, .98, -.94),
        (0.82, .86, -.84),
        (0.92, .62, -.62),
        (0.97, .36, -.40),
        (1.00, .16, -.24)
    ]
    back  = ['#1e2428', '#323c44', '#4c5c68', '#6e8292', '#96acbe', '#c6dcee']
    flank = ['#262c32', '#3e4650', '#5c6876', '#8292a4', '#acc0d4', '#dce8f8']
    belly = ['#2a3036', '#424c56', '#64707e', '#8c9aa8', '#b8c6d4', '#eef4fa']
    F = Fish('channel_catfish', 52, 12.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=10, eye=(0.86, 0.34, 2, '#c4ccd4'))
    B = F.B
    # Scattered small black spots along flanks
    rng = np.random.RandomState(8)
    for u, t in zip(rng.uniform(.10, .80, 18), rng.uniform(.18, .62, 18)):
        F.marks += [m_spot(B, u, t, 0.45, '#12181e')]
    # Deeply forked tail, adipose, 4 pairs of barbels
    c = caudal(B, 'deepfork', 9.6, col='#6e8292')
    d = dorsal(B, .52, .64, 5.6, 'tri', col='#6e8292', n=6)
    ad = adipose(B, .20, 3.4, 2.2, col='#6e8292')
    a = anal(B, .10, .32, 3.6, 'round', col='#8292a4', n=10)
    pel = pelvic(B, .46, 3.2, col='#96acbe')
    pec = pectoral(B, .82, .70, 4.6, ang=-10, width=0.35, col='#acc0d4')
    b1 = barbel(B, .99, .55, 6.0, -5, '#1e2428') # Long maxillary barbel
    b2 = barbel(B, .97, .80, 3.6, -45, '#b8c6d4') # Chin barbel
    b3 = barbel(B, .95, .90, 3.0, -75, '#b8c6d4')
    b4 = barbel(B, .97, .25, 2.4, 30, '#1e2428') # Nasal barbel
    F.fins += [c, d, ad, a, pel, pec, b1, b2, b3, b4]
    F.mouth = (.62, 1.6)
    return F

def flathead_catfish():
    # 10. Flathead Catfish: Pylodictis olivaris - heavy flathead, jutting lower jaw, mottled yellow-brown/olive, square tail with pale upper tip
    P = [
        (0.00, .36, -.36),
        (0.10, .50, -.48),
        (0.30, .84, -.84),
        (0.50, .98, -.98),
        (0.66, 1.0, -1.0),
        (0.80, .88, -.94),
        (0.90, .64, -.86),
        (0.96, .38, -.74),
        (1.00, .16, -.60)
    ]
    back  = ['#262012', '#3e341e', '#5c4e2e', '#826e42', '#ac945c', '#daba80']
    flank = ['#2c2416', '#463a24', '#665636', '#907a4e', '#bc9f68', '#e8cc94']
    belly = ['#302a1c', '#4a422e', '#6e6246', '#968864', '#c2b48e', '#f0e6c4']
    F = Fish('flathead_catfish', 58, 14.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=9, eye=(0.88, 0.30, 1, '#c8aa68'))
    B = F.B
    # Mottled dark patches
    rng = np.random.RandomState(9)
    for u, t in zip(rng.uniform(.06, .86, 16), rng.uniform(.12, .66, 16)):
        F.marks += [m_spot(B, u, t, 1.3 + .5 * rng.rand(), '#1e180e')]
    # Square/truncate tail with pale tip on upper lobe
    t = caudal(B, 'truncate', 9.0, col='#826e42')
    t['band'] = [(lambda X, Y, B=B: Y > 2.6, '#faecc0')] # Pale white/cream upper tip
    d = dorsal(B, .54, .66, 5.4, 'round', col='#826e42', n=6)
    ad = adipose(B, .16, 5.4, 2.8, col='#826e42')
    a = anal(B, .10, .28, 4.0, 'round', col='#907a4e', n=9)
    pel = pelvic(B, .46, 3.6, col='#ac945c')
    pec = pectoral(B, .82, .76, 5.0, ang=-6, width=0.35, col='#bc9f68')
    b1 = barbel(B, .98, .50, 3.4, 0, '#262012')
    b2 = barbel(B, .96, .82, 2.4, -50, '#c2b48e')
    b3 = barbel(B, .94, .90, 2.2, -78, '#c2b48e')
    F.fins += [t, d, ad, a, pel, pec, b1, b2, b3]
    F.mouth = (.66, 2.4) # Jutting lower jaw
    return F

def bowfin():
    # 11. Bowfin: Amia calva - cylindrical living fossil, long rippling dorsal fin, black eyespot ringed orange at upper caudal base
    P = [
        (0.00, .48, -.48),
        (0.08, .66, -.64),
        (0.22, .88, -.86),
        (0.42, 1.0, -.98),
        (0.60, 1.0, -.98),
        (0.76, .94, -.92),
        (0.88, .78, -.72),
        (0.95, .54, -.48),
        (1.00, .30, -.28)
    ]
    back  = ['#1c2616', '#2e3e24', '#445c36', '#62844e', '#88b26e', '#bae29c']
    flank = ['#242e1c', '#38482e', '#526842', '#728e5e', '#9abb82', '#ccf0b2']
    belly = ['#2a3222', '#404c36', '#5c6c50', '#809472', '#abc09c', '#dcecd0']
    F = Fish('bowfin', 58, 13.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=9, eye=(0.88, 0.36, 2, '#c8a848'))
    B = F.B
    # Dark mottling
    rng = np.random.RandomState(10)
    for u, t in zip(rng.uniform(.06, .82, 14), rng.uniform(.12, .66, 14)):
        F.marks += [m_spot(B, u, t, 1.2 + .5 * rng.rand(), '#141c10')]
    # Black eyespot ringed in fiery orange at upper tail base!
    F.marks += [m_spot(B, .03, .32, 1.8, '#f07820'), m_spot(B, .03, .32, 1.1, '#0c0e08')]
    # Long rippling dorsal fin covering most of the back
    df = dorsal(B, .18, .70, 3.6, 'flat', col='#62844e', lean=0.0, n=30, amp=0.9)
    df['wave'] = 3.0
    c = caudal(B, 'round', 9.4, col='#62844e')
    a = anal(B, .10, .20, 3.4, 'round', col='#728e5e', n=6)
    pel = pelvic(B, .50, 3.2, col='#88b26e')
    pec = pectoral(B, .82, .72, 4.6, ang=-10, width=0.40, col='#9abb82')
    barb = barbel(B, .995, .30, 1.6, 40, '#2e3e24') # Short tube nostrils
    F.fins += [c, df, a, pel, pec, barb]
    F.gill = (.82, .20, .85, 1.6)
    F.mouth = (.56, 3.0)
    return F

def spotted_gar():
    # 12. Spotted Gar: Lepisosteus oculatus - medium-length snout, dark round spots all over head/body/fins, dorsal/anal set far back
    # Unique gar profile with snout
    snout = 0.16
    P = [
        (0.00, .50, -.50),
        (0.08, .74, -.72),
        (0.20, .92, -.90),
        (0.40, 1.0, -1.0),
        (0.56, 1.0, -.98),
        (0.66, .94, -.90),
        (1 - snout - .06, .80, -.74),
        (1 - snout, .52, -.48),
        (1 - snout * .6, .40, -.38),
        (1.00, .30, -.28)
    ]
    back  = ['#242014', '#3c3622', '#585034', '#7c724c', '#a69a6a', '#d6ca98']
    flank = ['#2a261a', '#443e2c', '#645c42', '#8c8260', '#b8ae86', '#ebdcb4']
    belly = ['#2e2c20', '#484434', '#6a6450', '#928c72', '#c0baa2', '#eee8d4']
    F = Fish('spotted_gar', 62, 10.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=8, eye=(0.79, 0.36, 2, '#c8a444'))
    B = F.B
    # Distinct round dark spots all over head, body and fins
    sp = '#14120a'
    for t, us in ((.24, np_r(.06, .76, 12)), (.48, np_r(.10, .74, 11)), (.70, np_r(.06, .72, 11))):
        for u in us:
            F.marks += [m_spot(B, u, t, 0.70, sp)]
    # Spotted tail and fins set far back
    tail = caudal(B, 'round', 8.4, col='#8c8260')
    tail['band'] = [(lambda X, Y: (np.round(X * .6) + np.round(Y * .6)) % 2 == 0, '#1e1a0e')]
    d = dorsal(B, .06, .16, 4.6, 'round', col='#7c724c', n=7)
    d['band'] = [(lambda X, Y: (np.round(X * .6) + np.round(Y * .6)) % 2 == 0, '#1e1a0e')]
    a = anal(B, .04, .15, 4.4, 'round', col='#8c8260', n=7)
    a['band'] = [(lambda X, Y: (np.round(X * .6) + np.round(Y * .6)) % 2 == 0, '#1e1a0e')]
    pel = pelvic(B, .40, 3.4, col='#a69a6a')
    pec = pectoral(B, .74, .78, 3.6, col='#b8ae86')
    F.fins += [tail, d, a, pel, pec]
    F.gill = (.76, .25, .85, 1.0)
    F.mouth = (.50, 4.0)
    return F

def longnose_gar():
    # 13. Longnose Gar: Lepisosteus osseus - very long narrow beak (~2x head length), dark spots on rear body and fins
    P = [
        (0.00, .50, -.50),
        (0.08, .74, -.72),
        (0.20, .92, -.90),
        (0.40, 1.0, -1.0),
        (0.56, 1.0, -.98),
        (0.64, .94, -.90),
        (0.68, .76, -.72),
        (0.72, .52, -.46),
        (0.78, .40, -.36),
        (0.90, .36, -.32),
        (1.00, .30, -.26)
    ]
    back  = ['#242416', '#3c3c26', '#585838', '#7c7c52', '#a6a674', '#d6d6a4']
    flank = ['#2a2a1c', '#444430', '#646448', '#8c8c68', '#b8b890', '#eaeac0']
    belly = ['#2e2e24', '#48483c', '#6a6a5a', '#929280', '#c0c0b0', '#f0f0e6']
    F = Fish('longnose_gar', 76, 9.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=8, eye=(0.69, 0.36, 2, '#d0b04c'))
    B = F.B
    # Spots on rear body only
    sp = '#16160c'
    for u, t in ((.06, .30), (.12, .60), (.18, .36), (.24, .62), (.08, .50), (.30, .30)):
        F.marks += [m_spot(B, u, t, 0.70, sp)]
    # Spots on fins
    spots = [(lambda X, Y: (np.round(X * .6) + np.round(Y * .6)) % 3 == 0, '#1c1c10')]
    tail = caudal(B, 'round', 8.0, col='#8c8c68')
    tail['band'] = spots
    d = dorsal(B, .05, .14, 4.4, 'round', col='#7c7c52', n=7)
    d['band'] = spots
    a = anal(B, .04, .13, 4.2, 'round', col='#8c8c68', n=7)
    a['band'] = spots
    pel = pelvic(B, .36, 3.4, col='#a6a674')
    pec = pectoral(B, .62, .78, 3.4, col='#b8b890')
    F.fins += [tail, d, a, pel, pec]
    F.gill = (.62, .25, .85, 1.0)
    F.mouth = (.50, 2.0)
    return F

def alligator_gar():
    # 14. Alligator Gar: Atractosteus spatula - giant broad alligator-like snout, heavy armored body, dark blotches on rear fins
    snout = 0.13
    P = [
        (0.00, .50, -.50),
        (0.08, .74, -.72),
        (0.20, .92, -.90),
        (0.40, 1.0, -1.0),
        (0.56, 1.0, -.98),
        (0.66, .94, -.90),
        (1 - snout - .06, .80, -.74),
        (1 - snout, .52, -.48),
        (1 - snout * .6, .40, -.38),
        (1.00, .30, -.28)
    ]
    back  = ['#221e14', '#383222', '#524a34', '#746a4c', '#9e926e', '#ccbe98']
    flank = ['#28241a', '#403a2c', '#5e5642', '#847a60', '#b0a486', '#dfd2b2']
    belly = ['#2c281e', '#464032', '#66604e', '#8e8670', '#bcbaa0', '#eee8d4']
    F = Fish('alligator_gar', 96, 15.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=7, eye=(0.83, 0.34, 2, '#c8a444'))
    B = F.B
    # Heavy mottled dark blotches and armor dashes
    rng = np.random.RandomState(14)
    for u, t in zip(rng.uniform(.04, .80, 22), rng.uniform(.12, .70, 22)):
        F.marks += [m_spot(B, u, t, 1.4 + .6 * rng.rand(), '#18140c')]
    for k, t in enumerate((.32, .50)):
        F.marks += [m_dash(B, .04, .80, t, 0.8, -1, 3.0, 1.2, off=k * 1.4)]
    # Snout tooth row / jaw line
    F.marks += [m_stripe(B, .88, 1.0, .50, 0.7, '#1e1a10')]
    # Dark blotches on rear fins
    blot = [(lambda X, Y: (np.round(X * .5) + np.round(Y * .5)) % 2 == 0, '#1c180e')]
    tail = caudal(B, 'round', 13.0, col='#847a60')
    tail['band'] = blot
    d = dorsal(B, .06, .15, 6.4, 'round', col='#746a4c', n=7)
    d['band'] = blot
    a = anal(B, .04, .14, 6.0, 'round', col='#847a60', n=7)
    a['band'] = blot
    pel = pelvic(B, .40, 5.0, col='#9e926e')
    pec = pectoral(B, .78, .80, 5.4, col='#b0a486')
    F.fins += [tail, d, a, pel, pec]
    F.gill = (.80, .25, .85, 1.4)
    F.mouth = (.52, 9.0) # Broad alligator snout
    return F

def paddlefish():
    # 15. Paddlefish: Polyodon spathula - huge paddle snout (~1/3 length), tiny eye, huge pointed opercular flap, heterocercal shark tail
    P = [
        (0.00, .26, -.24),
        (0.08, .44, -.40),
        (0.20, .76, -.70),
        (0.36, .98, -.90),
        (0.50, 1.0, -.92),
        (0.60, .90, -.86),
        (0.66, .62, -.60),
        (0.70, .42, -.40),
        (0.76, .34, -.32),
        (0.90, .34, -.32),
        (0.97, .40, -.36),
        (1.00, .32, -.28)
    ]
    back  = ['#222628', '#383e42', '#525a60', '#748088', '#9eaab4', '#cad6e2']
    flank = ['#282c30', '#40464c', '#5e666e', '#84909a', '#b0bcc8', '#dce6f2']
    belly = ['#2e3236', '#464c52', '#687078', '#909aa2', '#bcc6d0', '#ecf2f8']
    F = Fish('paddlefish', 92, 14.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=8, eye=(0.665, 0.40, 1, '#d0d8e0'))
    B = F.B
    # Huge pointed gill flap reaching back along side
    F.marks += [m_poly(B, [(.60, .20), (.44, .50), (.60, .84), (.63, .50)], '#1c2024')]
    # Sensory electro-receptors along paddle snout
    for u in np_r(.74, .98, 8):
        F.marks += [m_spot(B, u, .50, 0.50, '#1c2024')]
    # Shark-like heterocercal tail with longer upper lobe
    c = caudal(B, 'hetero', 13.0, col='#748088', upper=1.3, lower=0.9)
    d = dorsal(B, .18, .30, 6.0, 'tri', col='#748088', lean=0.6, n=7)
    a = anal(B, .14, .26, 5.0, 'tri', col='#84909a', n=6)
    pel = pelvic(B, .36, 4.0, col='#9eaab4')
    pec = pectoral(B, .58, .78, 5.6, ang=-20, width=0.40, col='#b0bcc8')
    F.fins += [c, d, a, pel, pec]
    F.mouth = (.70, 2.0)
    return F

SCENE = {
    'bluegill': dict(band=(60, 220), speed=16, fps=8, crowd=70),
    'redear_sunfish': dict(band=(120, 240), speed=14, fps=8, crowd=70),
    'warmouth': dict(band=(140, 250), speed=12, fps=8, crowd=65, rest=(1.0, 3.0)),
    'white_crappie': dict(band=(40, 200), speed=16, fps=8, crowd=75, rest=(0.8, 2.5)),
    'largemouth_bass': dict(band=(40, 220), speed=20, fps=8, crowd=110, rest=(1.0, 3.0)),
    'freshwater_drum': dict(band=(150, 250), speed=16, fps=8, crowd=100),
    'bigmouth_buffalo': dict(band=(60, 220), speed=16, fps=7, crowd=120),
    'threadfin_shad': dict(band=(0, 110), speed=28, fps=9, crowd=60),
    'channel_catfish': dict(band=(190, 256), speed=16, fps=8, crowd=110, rest=(1.0, 3.0)),
    'flathead_catfish': dict(band=(200, 258), speed=12, fps=7, crowd=120, rest=(2.0, 5.0)),
    'bowfin': dict(band=(130, 250), speed=14, fps=8, crowd=110, rest=(1.0, 3.0)),
    'spotted_gar': dict(band=(0, 120), speed=14, fps=7, crowd=110, rest=(2.0, 5.0)),
    'longnose_gar': dict(band=(0, 130), speed=16, fps=7, crowd=120, rest=(1.5, 4.0)),
    'alligator_gar': dict(band=(20, 200), speed=12, fps=6, crowd=160, rest=(2.0, 5.0)),
    'paddlefish': dict(band=(60, 230), speed=14, fps=6, crowd=150, rest=(1.0, 3.0)),
}
