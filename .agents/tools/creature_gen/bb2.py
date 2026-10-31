"""Billabong batch 2 - grunters, archerfish, catfish, needlefish, showpieces; redesigned v5 cel-shading."""
import numpy as np
from swim import Fish, tooth, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from v3h import m_hline, scatter, fin_spots, trail
from sp1 import np_r
import pal; pal.use('bb')
from pal import ramp

ALL = ['spangled_perch', 'banded_grunter', 'sooty_grunter', 'seven_spot_archerfish', 'primitive_archerfish', 'mouth_almighty', 'bony_bream',
       'hyrtls_tandan', 'rendahls_catfish', 'salmon_tailed_catfish', 'freshwater_longtom', 'snub_nosed_garfish', 'barramundi', 'northern_saratoga',
       'oxeye_tarpon', 'australian_lungfish', 'freshwater_sawfish']

def make_bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.84, 0.84)):
    return [(b1[0], b1[1], back), (b2[0], b2[1], flank), (1.01, 1.01, belly)]

def np_r(a, b, n):
    return np.linspace(a, b, n)

# -------------------------------------------------------------------------
# 17 UNIQUE SPECIES REDESIGNS (BILLABONG BATCH 2 - MEDIUM & LARGE FISH)
# -------------------------------------------------------------------------

def spangled_perch():
    # 1. Spangled Perch: hardy grunter, silvery-olive peppered with distinct rust-red/bronze spangles, dusky fins
    P = [
        (0.00, .32, -.30),
        (0.12, .48, -.46),
        (0.28, .82, -.78),
        (0.46, .98, -.94),
        (0.62, 1.0, -.96),
        (0.76, .90, -.86),
        (0.88, .66, -.58),
        (0.96, .38, -.30),
        (1.00, .12, -.10)
    ]
    back  = ['#1e2418', '#343e2a', '#4e5c3e', '#6e8056', '#98b07a', '#cce0b2']
    flank = ['#262a1c', '#404630', '#5e6646', '#828c60', '#b0be86', '#e0ecc2']
    belly = ['#2c3022', '#484e38', '#6a7252', '#909c72', '#bcc89c', '#ecf4d6']
    F = Fish('spangled_perch', 32, 12.8, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=15, eye=(0.84, 0.40, 2, '#d4ac50'))
    B = F.B
    # Distinct rust-red / copper spangles across flank
    sp_col = '#b84c24'
    for u_s, t_s in scatter(16, .15, .80, .20, .80, seed=0.42, gap=0.08):
        F.marks += [m_spot(B, u_s, t_s, 0.65, sp_col)]
    # Dusky olive fins with spiny first dorsal
    fin_col = '#98b07a'
    d = dorsal(B, .28, .66, 4.4, 'spiny', col=fin_col, lean=0.3, n=14)
    a = anal(B, .16, .36, 3.4, 'tri', col=fin_col, lean=0.3, n=10)
    c = caudal(B, 'emarg', 6.4, col=fin_col)
    pel = pelvic(B, .52, 2.6, col='#b0be86')
    pec = pectoral(B, .78, .64, 3.2, col='#b0be86')
    F.fins += [c, d, a, pel, pec]
    return F

def banded_grunter():
    # 2. Banded Grunter: silvery-gold grunter with 6 bold dark vertical bars and a black blotch on spiny dorsal
    P = [
        (0.00, .32, -.30),
        (0.12, .48, -.46),
        (0.28, .84, -.80),
        (0.48, 1.0, -.96),
        (0.64, 1.0, -.94),
        (0.78, .88, -.84),
        (0.88, .66, -.58),
        (0.96, .38, -.30),
        (1.00, .10, -.10)
    ]
    back  = ['#222014', '#3c3822', '#585232', '#7c7446', '#aba064', '#decfa0']
    flank = ['#282616', '#444026', '#66603a', '#8e8652', '#beba76', '#eedeb0']
    belly = ['#2e2c1a', '#4a462c', '#6e6842', '#968e5c', '#c6be88', '#f2ecd0']
    F = Fish('banded_grunter', 30, 12.4, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=15, eye=(0.84, 0.40, 2, '#d4ac50'))
    B = F.B
    # 6 bold dark vertical bars
    bar_col = '#18160c'
    for u_bar in np.linspace(.22, .76, 6):
        F.marks += [m_bar(B, u_bar, .12, .88, 1.4, bar_col)]
    # Spiny dorsal with jet-black blotch on middle spines
    d = dorsal(B, .28, .68, 4.4, 'spiny', col='#aba064', lean=0.3, n=14)
    d['band'] = [(lambda X, Y, B=B: (X > .42 * B.L) & (X < .54 * B.L) & (Y > B.top(np.clip(X, 0, B.L)) + 1.4), '#0c0a06')]
    a = anal(B, .16, .36, 3.4, 'tri', col='#beba76', lean=0.3, n=10)
    c = caudal(B, 'emarg', 6.2, col='#beba76')
    pel = pelvic(B, .52, 2.6, col='#beba76')
    pec = pectoral(B, .78, .64, 3.2, col='#beba76')
    F.fins += [c, d, a, pel, pec]
    return F

def sooty_grunter():
    # 3. Sooty Grunter: massive deep grunter, uniform sooty charcoal-black with heavy thick lips and dark fins
    P = [
        (0.00, .36, -.34),
        (0.12, .54, -.52),
        (0.28, .90, -.86),
        (0.48, 1.0, -.98),
        (0.64, 1.0, -.98),
        (0.78, .92, -.90),
        (0.88, .74, -.70),
        (0.96, .48, -.46),
        (1.00, .18, -.22)   # thick heavy lips
    ]
    back  = ['#10100e', '#1c1c18', '#2c2c26', '#424238', '#646454', '#969680']
    flank = ['#141410', '#22221c', '#34342a', '#4c4c3e', '#6e6e5a', '#a0a088']
    belly = ['#181814', '#282820', '#3c3c30', '#545444', '#787862', '#aaaa92']
    F = Fish('sooty_grunter', 38, 17.0, P, make_bands(back, flank, belly, (0.38, 0.42), (0.86, 0.86)), tilt=14, eye=(0.84, 0.40, 2, '#b49454'))
    B = F.B
    # Large heavy spiny dorsal and rounded tail
    d = dorsal(B, .26, .72, 5.0, 'spiny', col='#424238', lean=0.3, n=16)
    a = anal(B, .16, .38, 4.0, 'tri', col='#4c4c3e', lean=0.3, n=10)
    c = caudal(B, 'emarg', 7.4, col='#424238')
    pel = pelvic(B, .52, 3.2, col='#4c4c3e')
    pec = pectoral(B, .78, .64, 3.8, col='#4c4c3e')
    F.fins += [c, d, a, pel, pec]
    return F

def seven_spot_archerfish():
    # 4. Seven-Spot Archerfish (Toxotes chatareus): flat-topped archerfish, big eye, sharply upturned mouth, silver-white with 6-7 bold black blotches
    P = [
        (0.00, .36, -.36),
        (0.12, .50, -.50),
        (0.28, .80, -.86),
        (0.46, .92, -1.0),
        (0.62, .96, -.98),
        (0.76, .96, -.88),
        (0.86, .84, -.68),
        (0.95, .56, -.42),
        (1.00, .24, -.12)   # flat top, sharp upturned jaw
    ]
    back  = ['#1c221c', '#2e382e', '#445244', '#607260', '#889e88', '#bccfbc']
    flank = ['#222a22', '#364236', '#4c5c4c', '#6c806c', '#98b098', '#d0e0d0']
    belly = ['#283028', '#3e4a3e', '#566656', '#768a76', '#a4bca4', '#dcecd8']
    F = Fish('seven_spot_archerfish', 32, 14.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=12, eye=(0.86, 0.36, 2, '#d4c060'))
    B = F.B
    # 6-7 bold black blotches along upper back/flank
    d_col = '#101610'
    for u_bl, t_bl, r_bl in ((.22, .24, 1.4), (.32, .32, 1.8), (.42, .26, 1.3), (.54, .34, 2.0), (.64, .28, 1.4), (.76, .36, 1.8)):
        F.marks += [m_spot(B, u_bl, t_bl, r_bl, d_col)]
    # Dorsal set far back over anal fin
    d = dorsal(B, .16, .38, 4.4, 'tri', col='#889e88', lean=0.4, n=10)
    a = anal(B, .12, .44, 4.0, 'tri', col='#98b098', lean=0.4, n=12)
    c = caudal(B, 'emarg', 6.6, col='#98b098')
    pel = pelvic(B, .52, 2.6, col='#98b098')
    pec = pectoral(B, .78, .64, 3.4, col='#98b098')
    F.fins += [c, d, a, pel, pec]
    return F

def primitive_archerfish():
    # 5. Primitive Archerfish (Toxotes lorentzi): slender archerfish, olive-gold with rows of fine dark spots along upper back, dark tail bar
    P = [
        (0.00, .34, -.34),
        (0.12, .46, -.46),
        (0.28, .76, -.80),
        (0.46, .88, -.94),
        (0.62, .94, -.92),
        (0.76, .94, -.84),
        (0.86, .82, -.64),
        (0.95, .52, -.38),
        (1.00, .20, -.10)   # flat head, upturned mouth
    ]
    back  = ['#221e10', '#3a341c', '#564e2a', '#786c3a', '#a69654', '#decda0']
    flank = ['#262214', '#3e361e', '#5e522e', '#847442', '#b2a05e', '#e6d8a8']
    belly = ['#2c2818', '#463e26', '#685c3a', '#908254', '#c0b27e', '#eee6be']
    F = Fish('primitive_archerfish', 30, 12.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=12, eye=(0.86, 0.36, 2, '#d4c060'))
    B = F.B
    # Rows of fine dark spots along upper flank
    d_col = '#1a160c'
    for u_s in (.20, .32, .44, .56, .68):
        F.marks += [m_spot(B, u_s, .26, 0.7, d_col), m_spot(B, u_s + .06, .40, 0.7, d_col)]
    # Dark bar across tail base
    F.marks += [m_bar(B, .04, .12, .88, 1.2, d_col)]
    # Rear set fins
    d = dorsal(B, .16, .38, 4.0, 'tri', col='#a69654', lean=0.4, n=10)
    a = anal(B, .12, .44, 3.6, 'tri', col='#b2a05e', lean=0.4, n=12)
    c = caudal(B, 'emarg', 6.2, col='#b2a05e')
    pel = pelvic(B, .52, 2.4, col='#b2a05e')
    pec = pectoral(B, .78, .64, 3.2, col='#b2a05e')
    F.fins += [c, d, a, pel, pec]
    return F

def mouth_almighty():
    # 6. Mouth Almighty (Glossamia aprion): huge predatory head and mouth, mottled yellow-brown, dark radiating eye streaks, two dorsals, round tail
    P = [
        (0.00, .36, -.36),
        (0.12, .50, -.50),
        (0.28, .84, -.84),
        (0.46, 1.0, -.98),
        (0.62, 1.0, -1.0),
        (0.76, .94, -.96),
        (0.86, .80, -.84),
        (0.94, .56, -.62),
        (1.00, .24, -.40)   # massive cavernous mouth
    ]
    back  = ['#221c10', '#3c301c', '#5a482a', '#7e643c', '#ac8c54', '#dfc488']
    flank = ['#282012', '#44361e', '#66522e', '#8c7042', '#be9a5e', '#ecd094']
    belly = ['#2e2616', '#4a3c24', '#6e5a38', '#967c50', '#c8aa74', '#f4dea6']
    F = Fish('mouth_almighty', 30, 13.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=14, eye=(0.82, 0.38, 2, '#d4a840'))
    B = F.B
    # Dark streaks radiating from eye
    d_col = '#161208'
    F.marks += [m_stripe(B, .72, .86, [(.72, .58), (.86, .44)], 1.1, d_col)]
    F.marks += [m_stripe(B, .74, .88, [(.74, .72), (.88, .50)], 1.1, d_col)]
    # Soft mottling blotches on flank
    for u_bl, t_bl in ((.22, .48), (.36, .62), (.50, .44), (.64, .58)):
        F.marks += [m_spot(B, u_bl, t_bl, 1.5, d_col)]
    # Two separate dorsals and rounded tail
    d1 = dorsal(B, .54, .72, 4.0, 'tri', col='#ac8c54', lean=0.3, n=8)
    d2 = dorsal(B, .26, .48, 3.8, 'round', col='#ac8c54', lean=0.3, n=10)
    a = anal(B, .16, .38, 3.6, 'round', col='#be9a5e', lean=0.3, n=10)
    c = caudal(B, 'round', 6.2, col='#be9a5e')
    pel = pelvic(B, .52, 2.8, col='#be9a5e')
    pec = pectoral(B, .78, .66, 3.6, col='#be9a5e')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def bony_bream():
    # 7. Bony Bream (Nematalosa erebi): deep compressed herring, blunt downturned snout, bright reflective silver, post-opercular dark spot, trailing dorsal filament
    P = [
        (0.00, .30, -.30),
        (0.12, .46, -.44),
        (0.28, .84, -.86),
        (0.46, 1.0, -1.0),
        (0.62, 1.0, -.98),
        (0.76, .90, -.84),
        (0.88, .66, -.56),
        (0.95, .42, -.28),
        (1.00, .16, -.08)   # blunt downturned snout
    ]
    back  = ['#1a2424', '#2c3a3a', '#425454', '#5e7474', '#86a0a0', '#bdd0d0']
    flank = ['#202c2c', '#344444', '#4c6060', '#6c8686', '#96b2b2', '#cee0e0']
    belly = ['#263434', '#3c4c4c', '#566a6a', '#789090', '#a4bebe', '#dcf0f0']
    F = Fish('bony_bream', 32, 14.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=13, eye=(0.86, 0.42, 2, '#d0d8d4'))
    B = F.B
    # Distinct round dark shoulder spot behind gill cover
    F.marks += [m_spot(B, .74, .42, 1.3, '#101616')]
    # Dorsal fin with long trailing filament on last ray
    d = dorsal(B, .38, .56, 4.6, 'tri', col='#86a0a0', lean=0.4, n=12)
    fil = barbel(B, .38, 0, 5.0, 160, '#86a0a0')
    a = anal(B, .12, .42, 3.4, 'long', col='#96b2b2', lean=0.4, n=14)
    c = caudal(B, 'deepfork', 7.4, col='#96b2b2')
    pel = pelvic(B, .52, 2.6, col='#96b2b2')
    pec = pectoral(B, .78, .66, 3.4, col='#96b2b2')
    F.fins += [c, d, fil, a, pel, pec]
    return F

def hyrtls_tandan():
    # 8. Hyrtl's Tandan (Neosilurus hyrtlii): eel-tailed catfish, body tapering to pointed continuous fin fold, 4 pairs of barbels, warm yellow-brown
    P = [
        (0.00, .10, -.10),
        (0.08, .40, -.38),
        (0.24, .78, -.74),
        (0.44, .96, -.92),
        (0.62, 1.0, -.96),
        (0.78, .96, -.94),
        (0.90, .82, -.80),
        (0.96, .52, -.54),
        (1.00, .20, -.30)
    ]
    back  = ['#221e16', '#3a3426', '#564e3c', '#7a7056', '#a69a7a', '#ded4b0']
    flank = ['#282218', '#423a2a', '#60543e', '#86785a', '#b4a682', '#ecdcb6']
    belly = ['#2e281e', '#484032', '#685e4a', '#90846c', '#bebaa0', '#f2ead0']
    F = Fish('hyrtls_tandan', 40, 9.6, P, make_bands(back, flank, belly, (0.38, 0.42), (0.84, 0.86)), tilt=8, eye=(0.88, 0.34, 1, '#b4a478'))
    B = F.B
    # 4 pairs of barbels around mouth
    bc = '#ded4b0'
    bb1 = barbel(B, .99, .50, 4.0, 0, bc)
    bb2 = barbel(B, .97, .80, 2.8, -45, bc)
    bb3 = barbel(B, .95, .90, 2.4, -75, bc)
    bb4 = barbel(B, .98, .25, 2.0, 30, bc)
    # Continuous eel-tail dorsal and anal merging at pointed tip
    df = dorsal(B, .0, .46, 2.2, 'low', col='#a69a7a', lean=0.1, n=20)
    af = anal(B, .0, .54, 2.0, 'low', col='#b4a682', lean=0.1, n=24)
    cf = caudal(B, 'lance', 3.4, spread=2.8, col='#a69a7a')
    # Short spiny first dorsal
    d1 = dorsal(B, .56, .68, 3.4, 'tri', col='#a69a7a', lean=0.3, n=6)
    pel = pelvic(B, .56, 2.2, col='#b4a682')
    pec = pectoral(B, .82, .68, 3.2, col='#a69a7a')
    F.fins += [cf, df, af, d1, pel, pec, bb1, bb2, bb3, bb4]
    return F

def rendahls_catfish():
    # 9. Rendahl's Catfish (Porochilus rendahli): small eel-tailed catfish, translucent pinkish-brown, low continuous fin fold, delicate barbels
    P = [
        (0.00, .10, -.10),
        (0.08, .36, -.34),
        (0.24, .72, -.68),
        (0.44, .92, -.88),
        (0.62, 1.0, -.94),
        (0.78, .96, -.92),
        (0.90, .80, -.76),
        (0.96, .48, -.48),
        (1.00, .18, -.26)
    ]
    back  = ['#241a18', '#3e2e2a', '#5c4640', '#82645c', '#b08a80', '#e4beb4']
    flank = ['#2a201c', '#463630', '#665048', '#8e7268', '#be9c92', '#ecc8be']
    belly = ['#302422', '#4c3c38', '#6e5a52', '#967e76', '#c6aca4', '#f2d6ce']
    F = Fish('rendahls_catfish', 32, 7.6, P, make_bands(back, flank, belly, (0.38, 0.42), (0.84, 0.86)), tilt=9, eye=(0.88, 0.34, 1, '#b09080'))
    B = F.B
    # Barbels
    bc = '#e4beb4'
    bb1 = barbel(B, .99, .50, 3.0, 0, bc)
    bb2 = barbel(B, .97, .80, 2.2, -45, bc)
    bb3 = barbel(B, .95, .90, 1.8, -75, bc)
    # Continuous low fin fold round pointed tail
    df = dorsal(B, .0, .42, 1.8, 'low', col='#b08a80', lean=0.1, n=16)
    af = anal(B, .0, .50, 1.6, 'low', col='#be9c92', lean=0.1, n=20)
    cf = caudal(B, 'lance', 2.8, spread=2.4, col='#b08a80')
    d1 = dorsal(B, .54, .64, 2.8, 'tri', col='#b08a80', lean=0.3, n=5)
    pel = pelvic(B, .54, 1.8, col='#be9c92')
    pec = pectoral(B, .82, .66, 2.6, col='#b08a80')
    F.fins += [cf, df, af, d1, pel, pec, bb1, bb2, bb3]
    return F

def salmon_tailed_catfish():
    # 10. Salmon-Tailed Catfish (Neoarius graeffei): fork-tailed catfish, blue-grey back, silver sides, bony head shield, salmon-pink caudal fin, adipose fin
    P = [
        (0.00, .32, -.30),
        (0.12, .46, -.42),
        (0.30, .84, -.78),
        (0.50, 1.0, -.94),
        (0.68, .98, -.94),
        (0.82, .86, -.84),
        (0.92, .62, -.62),
        (0.97, .36, -.40),
        (1.00, .16, -.24)
    ]
    back  = ['#1c242c', '#2c3846', '#425468', '#5e7692', '#84a2c4', '#b8d2ee']
    flank = ['#222a34', '#34404e', '#4c5c70', '#6a809a', '#92aacc', '#c6daf4']
    belly = ['#28303a', '#3a4654', '#526274', '#72869c', '#9eb2cc', '#d2e0f4']
    F = Fish('salmon_tailed_catfish', 44, 12.0, P, make_bands(back, flank, belly, (0.36, 0.40), (0.84, 0.86)), tilt=10, eye=(0.86, 0.34, 2, '#d4c898'))
    B = F.B
    # 3 pairs of barbels
    bc = '#b8d2ee'
    bb1 = barbel(B, .99, .50, 4.6, 0, bc)
    bb2 = barbel(B, .97, .80, 3.2, -45, bc)
    bb3 = barbel(B, .95, .90, 2.6, -75, bc)
    # Distinctive salmon-pink forked tail
    pink_tail = '#f48c7c'
    c = caudal(B, 'fork', 7.8, col=pink_tail, sig=True)
    d = dorsal(B, .52, .68, 4.4, 'tri', col='#84a2c4', lean=0.3, n=8)
    ad = adipose(B, .24, 3.6, 2.2, col='#84a2c4')
    a = anal(B, .14, .38, 3.4, 'round', col='#92aacc', lean=0.3, n=12)
    pel = pelvic(B, .48, 2.6, col='#92aacc')
    pec = pectoral(B, .80, .68, 3.8, col='#84a2c4')
    F.fins += [c, d, ad, a, pel, pec, bb1, bb2, bb3]
    return F

def freshwater_longtom():
    # 11. Freshwater Longtom (Strongylura krefftii): needlefish with both jaws drawn into long toothed beak, olive back, silver flank with blue-dark stripe
    P = [
        (0.00, .40, -.38),
        (0.08, .60, -.58),
        (0.20, .88, -.86),
        (0.42, 1.0, -1.0),
        (0.60, 1.0, -.98),
        (0.72, .92, -.90),
        (0.82, .76, -.76),
        (0.88, .50, -.52),
        (0.94, .28, -.30),
        (1.00, .14, -.14)   # both jaws drawn out into long needle beak
    ]
    back  = ['#1c2618', '#2e3e26', '#465c3a', '#648052', '#8cae74', '#c0dcac']
    flank = ['#222c1e', '#36442e', '#506444', '#708a60', '#9ab886', '#cee4c0']
    belly = ['#283224', '#3c4a36', '#586c4e', '#7c9270', '#a4be98', '#d8eed0']
    F = Fish('freshwater_longtom', 54, 6.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.84, 0.86)), tilt=7, eye=(0.74, 0.40, 2, '#d4c880'))
    B = F.B
    # Distinct dark blue-green lateral stripe
    F.marks += [m_stripe(B, .02, .80, [(.02, .50), (.80, .48)], 1.3, '#101c12')]
    # Both jaws teeth lines
    F.marks += [m_dash(B, .82, 1.0, .50, 0.6, '#0a120c', period=1.6, on=0.8)]
    # Dorsal and anal set far back
    d = dorsal(B, .10, .26, 3.2, 'round', col='#8cae74', lean=0.4, n=10)
    a = anal(B, .08, .26, 3.0, 'round', col='#9ab886', lean=0.4, n=10)
    c = caudal(B, 'fork', 6.0, col='#9ab886')
    pel = pelvic(B, .44, 1.8, col='#9ab886')
    pec = pectoral(B, .76, .60, 2.6, col='#9ab886')
    F.fins += [c, d, a, pel, pec]
    return F

def snub_nosed_garfish():
    # 12. Snub-Nosed Garfish (Arrhamphus sclerolepis): halfbeak with only short lower-jaw beak, silvery-green with dark lateral stripe, rear set fins
    P = [
        (0.00, .38, -.36),
        (0.08, .58, -.56),
        (0.20, .86, -.84),
        (0.42, 1.0, -1.0),
        (0.60, 1.0, -.98),
        (0.74, .92, -.90),
        (0.84, .70, -.78),
        (0.92, .46, -.62),
        (0.97, .24, -.54),
        (1.00, .10, -.48)   # extended lower beak only
    ]
    back  = ['#1a241e', '#2c3a30', '#445648', '#627a68', '#8aa494', '#bed6c6']
    flank = ['#202a24', '#324036', '#4a5c50', '#6a8272', '#94aca0', '#c8ded2']
    belly = ['#26302a', '#38463c', '#506256', '#72887a', '#9cb4a8', '#d0e6dc']
    F = Fish('snub_nosed_garfish', 38, 7.4, P, make_bands(back, flank, belly, (0.36, 0.40), (0.84, 0.86)), tilt=8, eye=(0.84, 0.40, 2, '#d4c880'))
    B = F.B
    # Dark lateral stripe
    F.marks += [m_stripe(B, .02, .84, [(.02, .50), (.84, .48)], 1.2, '#121a14')]
    # Rear set fins
    d = dorsal(B, .12, .28, 3.2, 'round', col='#8aa494', lean=0.4, n=9)
    a = anal(B, .10, .28, 3.0, 'round', col='#94aca0', lean=0.4, n=9)
    c = caudal(B, 'fork', 5.8, col='#94aca0')
    pel = pelvic(B, .46, 2.0, col='#94aca0')
    pec = pectoral(B, .80, .60, 2.6, col='#94aca0')
    F.fins += [c, d, a, pel, pec]
    return F

def barramundi():
    # 13. Barramundi (Lates calcarifer): massive predator, concave forehead profile, huge predatory mouth, glowing amber-red eye, tiered dorsals
    P = [
        (0.00, .34, -.34),
        (0.10, .48, -.46),
        (0.30, .86, -.82),
        (0.48, 1.0, -.96),
        (0.64, 1.0, -.96),
        (0.76, .86, -.90),
        (0.86, .64, -.74),
        (0.94, .40, -.50),
        (1.00, .16, -.32)   # concave snout profile, massive undershot jaw
    ]
    back  = ['#202216', '#363a24', '#525838', '#747c50', '#a0aa72', '#d4deaa']
    flank = ['#26281c', '#3e422c', '#5a6040', '#7e865c', '#abb482', '#dee6be']
    belly = ['#2c2e22', '#444834', '#62684c', '#88906c', '#b6bea8', '#e4ecce']
    F = Fish('barramundi', 52, 17.0, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=10, eye=(0.86, 0.38, 3, '#dc5024'))
    B = F.B
    # Tiered dorsals: spiny first dorsal, large soft second dorsal
    d1 = dorsal(B, .52, .74, 5.8, 'spiny', col='#a0aa72', lean=0.4, n=12)
    d2 = dorsal(B, .24, .48, 5.0, 'round', col='#abb482', lean=0.3, n=12)
    a = anal(B, .16, .38, 4.4, 'tri', col='#abb482', lean=0.4, n=10)
    c = caudal(B, 'round', 8.0, col='#abb482')
    pel = pelvic(B, .52, 3.4, col='#abb482')
    pec = pectoral(B, .78, .66, 4.2, col='#a0aa72')
    F.fins += [c, d1, d2, a, pel, pec]
    return F

def northern_saratoga():
    # 14. Northern Saratoga (Scleropages jardinii): ancient bonytongue, gold-olive with red-orange crescent on every scale, upturned mouth with chin barbels, large fan pectorals
    P = [
        (0.00, .36, -.36),
        (0.10, .50, -.50),
        (0.30, .82, -.86),
        (0.50, .94, -1.0),
        (0.70, .98, -.98),
        (0.84, 1.0, -.86),
        (0.92, .90, -.62),
        (0.97, .72, -.34),
        (1.00, .50, -.10)   # extreme flat dorsal surface, upturned mouth
    ]
    back  = ['#222212', '#3a3a1e', '#58582e', '#7c7c42', '#acaa60', '#dedea0']
    flank = ['#282614', '#424022', '#646034', '#8c864c', '#beba6e', '#eee8ac']
    belly = ['#2e2c1a', '#48462c', '#6c6842', '#96905c', '#c6c088', '#f2ecd0']
    F = Fish('northern_saratoga', 52, 13.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=9, eye=(0.86, 0.36, 3, '#d8bc50'))
    B = F.B
    # Red-orange scale crescents on flank
    cres = '#dc5824'
    for u_cr, t_cr in ((.22, .48), (.34, .60), (.46, .45), (.58, .62), (.70, .50), (.82, .64)):
        F.marks += [m_dash(B, u_cr, u_cr + .08, t_cr, 1.0, cres, period=2.2, on=1.2)]
    # 2 small chin barbels
    bb = barbel(B, .99, .15, 2.6, 20, col='#acaa60')
    # Rear set dorsal and anal near rounded tail
    d = dorsal(B, .12, .36, 4.4, 'round', col='#acaa60', lean=0.3, n=14)
    a = anal(B, .10, .44, 4.0, 'round', col='#beba6e', lean=0.3, n=16)
    c = caudal(B, 'round', 6.6, col='#beba6e')
    pel = pelvic(B, .52, 2.6, col='#beba6e')
    # Massive fan pectoral fin
    pec = pectoral(B, .82, .66, 5.0, col='#acaa60')
    F.fins += [c, d, a, pel, pec, bb]
    return F

def oxeye_tarpon():
    # 15. Oxeye Tarpon (Megalops cyprinoides): bright silver mirror tarpon, giant eye, upturned jaw, deeply forked tail, trailing dorsal filament
    P = [
        (0.00, .30, -.30),
        (0.10, .44, -.42),
        (0.28, .82, -.82),
        (0.46, 1.0, -.98),
        (0.62, 1.0, -.98),
        (0.76, .90, -.88),
        (0.88, .64, -.64),
        (0.95, .40, -.40),
        (1.00, .20, -.26)   # upturned lower jaw
    ]
    back  = ['#18262a', '#263a40', '#3a545c', '#547680', '#76a0ac', '#add0dc']
    flank = ['#1e2e34', '#2e424a', '#445e68', '#608492', '#84acc0', '#bcdce8']
    belly = ['#24363c', '#364c54', '#4e6a76', '#6c92a2', '#92bcc8', '#cce6f2']
    F = Fish('oxeye_tarpon', 46, 15.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.86)), tilt=10, eye=(0.85, 0.42, 3, '#d8e4ea'))
    B = F.B
    # Large dorsal with trailing filament
    d = dorsal(B, .40, .58, 4.8, 'tri', col='#76a0ac', lean=0.4, n=12)
    fil = barbel(B, .40, 0, 7.0, 160, '#76a0ac')
    a = anal(B, .14, .40, 3.8, 'tri', col='#84acc0', lean=0.4, n=14)
    c = caudal(B, 'deepfork', 8.2, col='#84acc0')
    pel = pelvic(B, .52, 2.8, col='#84acc0')
    pec = pectoral(B, .78, .66, 3.8, col='#76a0ac')
    F.fins += [c, d, fil, a, pel, pec]
    return F

def australian_lungfish():
    # 16. Australian Lungfish (Neoceratodus forsteri): heavy living fossil, olive-brown mottled body, 4 fleshy paddle-like lobed fins, continuous pointed tail fin, pale pink-orange belly
    P = [
        (0.00, .10, -.10),
        (0.08, .46, -.46),
        (0.24, .82, -.82),
        (0.44, .98, -.98),
        (0.62, 1.0, -1.0),
        (0.78, .96, -.96),
        (0.90, .80, -.80),
        (0.96, .54, -.54),
        (1.00, .24, -.24)
    ]
    back  = ['#1e1c12', '#34301e', '#4e482e', '#6e6642', '#968c5c', '#caa482']
    flank = ['#242016', '#3c3424', '#584e36', '#7a6e4e', '#a4966e', '#d8b898']
    belly = ['#2c2018', '#463226', '#664838', '#8e6650', '#be8c72', '#ecb8a0']
    F = Fish('australian_lungfish', 62, 11.6, P, make_bands(back, flank, belly, (0.38, 0.42), (0.80, 0.82)), tilt=8, eye=(0.90, 0.36, 2, '#d0b470'))
    B = F.B
    # Soft dark speckles on body
    d_col = '#14120a'
    for u_sp, t_sp in scatter(14, .15, .88, .20, .75, seed=0.55, gap=0.07):
        F.marks += [m_spot(B, u_sp, t_sp, 0.8, d_col)]
    # Continuous fin fold around pointed tail
    df = dorsal(B, .0, .44, 2.6, 'low', col='#968c5c', lean=0.1, n=20)
    af = anal(B, .0, .38, 2.4, 'low', col='#a4966e', lean=0.1, n=18)
    cf = caudal(B, 'lance', 3.8, spread=3.2, col='#968c5c')
    
    # 4 fleshy lobed paddle flippers (2 front pectorals, 2 rear pelvics)
    pec_near = pectoral(B, .80, .78, 6.2, ang=42, width=0.35, col='#caa482', sig=True)
    pec_far  = pectoral(B, .83, .64, 5.2, ang=24, width=0.32, col='#6e6642')
    pel_near = pectoral(B, .45, .82, 5.8, ang=48, width=0.34, col='#caa482', sig=True)
    pel_far  = pectoral(B, .48, .68, 4.8, ang=30, width=0.30, col='#6e6642')
    
    F.fins += [cf, df, af, pel_far, pel_near, pec_far, pec_near]
    F.mouth = (.56, 2.0)
    return F

def freshwater_sawfish():
    # 17. Freshwater Sawfish (Pristis pristis): massive shark-like ray, flat head ending in long toothed saw rostrum, 2 tall shark dorsals, wide pectoral wings
    P = [
        (0.00, .32, -.30),
        (0.08, .50, -.46),
        (0.20, .80, -.72),
        (0.36, .98, -.88),
        (0.50, 1.0, -.90),
        (0.60, .88, -.84),
        (0.66, .62, -.58),
        (0.70, .38, -.34),
        (0.80, .30, -.28),
        (0.92, .28, -.26),
        (1.00, .26, -.24)   # long straight saw rostrum
    ]
    back  = ['#222016', '#3a3626', '#545038', '#767050', '#a29c72', '#d6d0a4']
    flank = ['#28261a', '#403c2a', '#5c563e', '#807a58', '#aca67e', '#dedab0']
    belly = ['#2e2c20', '#464232', '#645e46', '#8a8464', '#b8b28c', '#e6e2c4']
    F = Fish('freshwater_sawfish', 72, 12.4, P, make_bands(back, flank, belly, (0.36, 0.40), (0.84, 0.86)), tilt=8, eye=(0.62, 0.32, 2, '#d4c480'))
    B = F.B
    # Sharp rostral teeth protruding OUTSIDE the top and bottom edges of rostrum
    F.fins += [tooth(B, .745 + .036 * i, s_, ln=0.7, gap=0.7, col='#fff4d0') for i in range(7) for s_ in (0, 1)]
    # Two tall shark-like dorsal fins
    d1 = dorsal(B, .42, .52, 5.8, 'tri', col='#a29c72', lean=0.6, n=7)
    d2 = dorsal(B, .16, .26, 4.6, 'tri', col='#a29c72', lean=0.6, n=6)
    c = caudal(B, 'hetero', 10.5, col='#aca67e', upper=1.2, lower=0.8)
    pel = pelvic(B, .36, 3.4, col='#aca67e')
    pec = pectoral(B, .56, .76, 6.4, ang=-25, width=0.5, col='#a29c72')
    F.fins += [c, d1, d2, pel, pec]
    F.mouth = (.70, 1.6)
    return F

SCENE = {
    'spangled_perch': dict(band=(60, 230), speed=20, fps=9, crowd=65),
    'banded_grunter': dict(band=(70, 230), speed=18, fps=9, crowd=65),
    'sooty_grunter': dict(band=(110, 245), speed=16, fps=8, crowd=85, rest=(1.0, 3.0)),
    'seven_spot_archerfish': dict(band=(0, 90), speed=18, fps=9, crowd=70, rest=(0.8, 2.5)),
    'primitive_archerfish': dict(band=(0, 100), speed=18, fps=9, crowd=65, rest=(0.8, 2.5)),
    'mouth_almighty': dict(band=(150, 250), speed=10, fps=8, crowd=60, rest=(2.0, 5.0)),
    'bony_bream': dict(band=(30, 200), speed=24, fps=9, crowd=65),
    'hyrtls_tandan': dict(band=(200, 258), speed=12, fps=8, crowd=65, rest=(1.0, 3.0)),
    'rendahls_catfish': dict(band=(200, 258), speed=12, fps=8, crowd=50, rest=(1.0, 3.0)),
    'salmon_tailed_catfish': dict(band=(180, 256), speed=16, fps=8, crowd=85),
    'freshwater_longtom': dict(band=(0, 60), speed=18, fps=8, crowd=90, rest=(1.5, 4.0)),
    'snub_nosed_garfish': dict(band=(0, 70), speed=22, fps=9, crowd=60),
    'barramundi': dict(band=(80, 240), speed=20, fps=8, crowd=120, rest=(1.0, 3.0)),
    'northern_saratoga': dict(band=(0, 90), speed=18, fps=8, crowd=110, rest=(1.0, 3.0)),
    'oxeye_tarpon': dict(band=(20, 180), speed=24, fps=8, crowd=100),
    'australian_lungfish': dict(band=(200, 256), speed=10, fps=6, crowd=130, rest=(2.0, 5.0)),
    'freshwater_sawfish': dict(band=(200, 256), speed=12, fps=6, crowd=140, rest=(1.5, 4.0)),
}
