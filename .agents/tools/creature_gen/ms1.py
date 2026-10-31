"""Marsh Swamp batch 1 - small swimmers (bitterlings, sticklebacks, killifish, pygmy sunfish...), defined from species names only.
v5 Cel-Shading Redesign: Unique silhouettes per species (no MIN/DEEPS/SUNF templates), zero dithering,
clean palettes with distinct swamp accents, high contrast against dark peat water."""
import numpy as np
import pal; pal.use('ms')
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from pal import ramp, FAM, fc
from v3h import m_hline, scatter, fin_spots, trail

ALL = ['european_bitterling', 'rosy_bitterling', 'sunbleak', 'medaka', 'topmouth_gudgeon', 'three_spined_stickleback', 'ninespine_stickleback',
       'okefenokee_pygmy_sunfish', 'blackbanded_sunfish', 'bluespotted_sunfish', 'banded_killifish', 'northern_redbelly_dace', 'golden_shiner',
       'paradise_fish', 'frog_tadpole']

def make_bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.84, 0.84)):
    return [(b1[0], b1[1], back), (b2[0], b2[1], flank), (1.01, 1.01, belly)]

def np_r(a, b, n):
    return np.linspace(a, b, n)

def european_bitterling():
    # 1. European Bitterling: deep compressed pearl-silver disc, iridescent indigo caudal streak, breeding rose throat/breast, red eye
    P = [(0, .30, -.30), (.10, .46, -.44), (.26, .84, -.80), (.45, 1.0, -.96), (.62, 1.0, -.96), (.76, .90, -.86), (.88, .66, -.62), (.96, .38, -.34), (1, .08, -.10)]
    back  = ['#1e242c', '#323c46', '#4e5a66', '#72808c', '#acc0cc', '#e2eef4']
    flank = ['#22262a', '#383e44', '#565e66', '#7c8690', '#b6c2cc', '#e8f0f6']
    belly = ['#2a2622', '#443c36', '#665c54', '#8e8278', '#c8c0b8', '#f0ece6']
    F = Fish('european_bitterling', 22, 10.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=20, eye=(0.82, 0.36, 2, '#d43424'))
    B = F.B
    # Signature electric indigo streak on caudal peduncle
    F.marks += [m_stripe(B, .04, .48, [(.04, .50), (.48, .48)], 1.6, '#3e6cc4')]
    # Delicate breeding rose blush on breast and throat
    rose = ['#441220', '#6c1e34', '#9e2c4c', '#cc4468', '#f08aa6', '#fcdce6']
    F.patches.append((lambda X, Y, U, T: (T > .60) & (U > .48), rose))
    F.fins += [caudal(B, 'fork', 6.4, col='#72808c'), dorsal(B, .36, .60, 4.4, 'tri', col='#72808c', lean=0.6),
               anal(B, .20, .34, 3.0, 'tri', col='#c8c0b8'), pelvic(B, .5, 2.4, col='#f08aa6', sig=True),
               pectoral(B, .76, .66, 3.0, col='#c8c0b8')]
    return F

def rosy_bitterling():
    # 2. Rosy Bitterling: breeding male glowing rose-violet all over, pale indigo caudal streak, crimson fins with black margins
    P = [(0, .30, -.30), (.10, .48, -.46), (.26, .86, -.82), (.45, 1.02, -.98), (.62, 1.0, -.96), (.76, .90, -.86), (.88, .66, -.62), (.96, .38, -.34), (1, .08, -.10)]
    back  = ['#321226', '#4e1e3c', '#722c58', '#9e427c', '#cc78aa', '#f4c0de']
    flank = ['#38162c', '#562444', '#7a3462', '#a64a86', '#d480b2', '#f8c8e4']
    belly = ['#2c1a24', '#462c3c', '#664258', '#8e627c', '#c49eb4', '#f0dce8']
    F = Fish('rosy_bitterling', 22, 10.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.82, 0.82)), tilt=20, eye=(0.82, 0.36, 2, '#e02830'))
    B = F.B
    # Pale indigo sheen line on peduncle
    F.marks += [m_stripe(B, .04, .44, [(.04, .50), (.44, .48)], 1.4, '#6488d8')]
    # Fiery crimson dorsal & anal with jet-black margins
    crimson = '#c82834'; edge = '#140c10'
    d = dorsal(B, .36, .60, 4.6, 'tri', col=crimson, lean=0.6, sig=True)
    d['band'] = [(lambda X, Y, B=B: Y > B.top(X) + 3.2, edge)]
    a = anal(B, .20, .34, 3.2, 'tri', col=crimson, sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(X) - 2.2, edge)]
    F.fins += [caudal(B, 'fork', 6.6, col='#cc78aa'), d, a,
               pelvic(B, .5, 2.4, col=crimson, sig=True), pectoral(B, .76, .66, 3.0, col='#c49eb4')]
    return F

def sunbleak():
    # 3. Sunbleak: slender luminous surface silverfish, sharp upturned mouth, brilliant reflective silver band with dark border
    P = [(0, .28, -.28), (.10, .38, -.38), (.28, .68, -.66), (.46, .92, -.88), (.62, 1.0, -.94), (.76, .90, -.86), (.88, .66, -.58), (.96, .34, -.28), (1, .06, -.06)]
    back  = ['#1a242c', '#2c3c48', '#445a6c', '#648098', '#9eb6cc', '#d8e8f4']
    flank = ['#202c34', '#344450', '#506676', '#7492a4', '#b0cada', '#e6f2f8']
    belly = ['#262e36', '#3c4852', '#586874', '#7c909e', '#bcd0dc', '#ecf4f8']
    F = Fish('sunbleak', 24, 7.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=25, eye=(0.82, 0.38, 2, '#d4d8c8'))
    B = F.B
    # Brilliant mirror-silver lateral stripe topped with narrow dark borderline
    F.marks += [m_stripe(B, .04, .86, [(.04, .50), (.86, .48)], 1.6, '#f2f8fc'),
                m_stripe(B, .06, .84, [(.06, .40), (.84, .38)], 1.0, '#1c2832')]
    F.fins += [caudal(B, 'fork', 6.4, col='#648098'), dorsal(B, .38, .58, 4.0, 'tri', col='#648098', lean=0.6),
               anal(B, .20, .34, 2.8, 'tri', col='#bcd0dc'), pelvic(B, .5, 2.4, col='#bcd0dc'),
               pectoral(B, .76, .66, 3.0, col='#bcd0dc')]
    return F

def medaka():
    # 4. Medaka: miniature flat-backed rice fish, upturned mouth, large glass eye, very long anal fin, square tail
    P = [(0, .34, -.34), (.10, .44, -.44), (.30, .74, -.78), (.50, .90, -.96), (.66, .94, -.94), (.80, .90, -.80), (.90, .76, -.58), (.96, .56, -.28), (1, .34, -.06)]
    back  = ['#221e10', '#3a341e', '#5a5232', '#82764a', '#baa874', '#ede2b8']
    flank = ['#262214', '#403a24', '#625a3a', '#8c8056', '#c4b684', '#f0e6c4']
    belly = ['#282618', '#423e28', '#645e40', '#8e8660', '#c8c094', '#f2eed0']
    F = Fish('medaka', 21, 7.0, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=25, eye=(0.80, 0.34, 3, '#e2e2cc'))
    B = F.B
    # Translucent brass mid-body sheen line
    F.marks += [m_stripe(B, .08, .74, [(.08, .50), (.74, .48)], 1.0, '#f2eed0'),
                m_hline(B, .10, .70, 0.0, 1.0, '#3a341e')]
    F.fins += [caudal(B, 'truncate', 5.0, col='#8c8056'),
               dorsal(B, .16, .26, 2.4, 'round', col='#8c8056', n=6),
               anal(B, .10, .52, 2.6, 'flat', col='#8c8056', n=14),
               pelvic(B, .54, 2.0, col='#c8c094'), pectoral(B, .78, .40, 2.8, col='#c8c094')]
    return F

def topmouth_gudgeon():
    # 5. Topmouth Gudgeon: small minnow with tiny upturned mouth, bold black lateral stripe, scale crescents, brass back
    P = [(0, .30, -.30), (.10, .42, -.40), (.28, .72, -.70), (.46, .94, -.92), (.62, 1.0, -.96), (.76, .90, -.86), (.88, .68, -.60), (.96, .38, -.30), (1, .10, -.10)]
    back  = ['#222010', '#3c3820', '#5e5834', '#867e4e', '#c0b67c', '#ece4b8']
    flank = ['#242416', '#3e3e26', '#606040', '#88885e', '#c2c294', '#eeeed0']
    belly = ['#262620', '#3e3e36', '#5e5e54', '#848478', '#c0c0b6', '#ecece4']
    F = Fish('topmouth_gudgeon', 23, 8.2, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=25, eye=(0.82, 0.36, 2, '#d4cc98'))
    B = F.B
    # Bold black lateral stripe from snout through eye to caudal base
    F.marks += [m_stripe(B, .04, .90, [(.04, .50), (.90, .46)], 1.8, '#18160c')]
    # Scale crescents along upper body
    for k, y in enumerate((1.8,)):
        def f(x, yy, uu, tt, y=y, k=k): return (uu > .14) & (uu < .78) & (np.abs(yy - y) <= 0.5) & (((x + 2.0 * k) % 3.6) < 1.6)
        F.marks.append((f, '#3c3820'))
    F.fins += [caudal(B, 'fork', 6.2, col='#867e4e'), dorsal(B, .38, .58, 3.8, 'tri', col='#867e4e', lean=0.6),
               anal(B, .20, .34, 2.8, 'tri', col='#c0c0b6'), pelvic(B, .5, 2.4, col='#c0c0b6'),
               pectoral(B, .76, .66, 3.0, col='#c0c0b6')]
    return F

def three_spined_stickleback():
    # 6. Three-Spined Stickleback: breeding male, green back, slate flank, blazing crimson throat/belly, electric blue eye, 3 free dorsal spines
    P = [(0, .24, -.24), (.10, .38, -.38), (.28, .74, -.72), (.46, 1.0, -.98), (.62, 1.0, -.96), (.76, .90, -.86), (.88, .64, -.56), (.96, .34, -.26), (1, .08, -.08)]
    back  = ['#162414', '#263e24', '#3c623a', '#5a9056', '#9cd096', '#daf2d6']
    flank = ['#1a2428', '#2a3a42', '#425864', '#628092', '#a0c0d2', '#dcf0f8']
    belly = ['#440608', '#721014', '#a41c22', '#dc2c34', '#f6787e', '#fcd2d4']
    F = Fish('three_spined_stickleback', 24, 8.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.64, 0.64)), tilt=20, eye=(0.82, 0.34, 2, '#48b8f0'))
    B = F.B
    # 3 distinct isolated dorsal spines
    d_spines = [m_bar(B, u, 1.4, 0, .40, '#f2f8fc') for u in (.68, .56, .44)]
    F.marks += d_spines
    # Soft dorsal, anal and keeled narrow tail stalk
    d = dorsal(B, .18, .36, 3.6, 'tri', col='#5a9056', lean=0.4)
    a = anal(B, .16, .32, 3.2, 'tri', col='#dc2c34', sig=True)
    # Strong pelvic spine
    pv = pelvic(B, .56, 3.2, col='#f2f8fc', sig=True)
    F.fins += [caudal(B, 'truncate', 5.4, col='#5a9056'), d, a, pv, pectoral(B, .78, .66, 3.4, width=0.6, col='#a0c0d2')]
    return F

def ninespine_stickleback():
    # 7. Ninespine Stickleback: slender elongate stickleback, row of 9 small spines along back, jet-black nuptial throat, brass-olive bars
    P = [(0, .22, -.22), (.10, .36, -.36), (.28, .70, -.68), (.48, .94, -.92), (.66, .98, -.94), (.80, .88, -.84), (.90, .64, -.54), (.97, .32, -.24), (1, .06, -.06)]
    back  = ['#1e2010', '#34381e', '#525a32', '#78844c', '#b4c284', '#e6f0c8']
    flank = ['#222416', '#3a3e26', '#5c623e', '#848e5c', '#c0cca0', '#ecf4d8']
    belly = ['#101210', '#1c201c', '#2c322c', '#444c44', '#7c867c', '#c6ccc6'] # Nuptial black throat/belly
    F = Fish('ninespine_stickleback', 26, 7.4, P, make_bands(back, flank, belly, (0.36, 0.40), (0.76, 0.76)), tilt=20, eye=(0.84, 0.36, 2, '#d4c888'))
    B = F.B
    # Soft dark vertical tiger bars
    F.marks += [m_bar(B, u, 1.8, .10, .70, '#242816') for u in np_r(.12, .64, 5)]
    # Row of 9 small spines
    spines = [m_bar(B, u, 1.0, 0, .25, '#d4cca0') for u in np_r(.38, .72, 7)]
    F.marks += spines
    F.fins += [caudal(B, 'round', 4.8, col='#78844c'), dorsal(B, .18, .34, 3.0, 'round', col='#78844c'),
               anal(B, .16, .30, 2.6, 'round', col='#848e5c'), pelvic(B, .56, 2.0, col='#c6ccc6'),
               pectoral(B, .80, .66, 3.2, col='#c0cca0')]
    return F

def okefenokee_pygmy_sunfish():
    # 8. Okefenokee Pygmy Sunfish: miniature near-black swamp gem, charcoal body dusted with glowing electric indigo flecks, rounded blue-edged fins
    P = [(0, .32, -.32), (.10, .50, -.48), (.26, .86, -.82), (.45, 1.0, -.98), (.62, 1.0, -.96), (.76, .90, -.86), (.86, .72, -.66), (.94, .46, -.42), (1, .12, -.18)]
    back  = ['#10141a', '#182028', '#24303c', '#344656', '#5c748c', '#a8c2dc']
    flank = ['#12161c', '#1c242c', '#283642', '#3a4e5e', '#66829c', '#b0cce4']
    belly = ['#14181e', '#202630', '#2e3844', '#425060', '#6e8296', '#b8cce0']
    F = Fish('okefenokee_pygmy_sunfish', 20, 10.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=15, eye=(0.82, 0.36, 2, '#4488d8'))
    B = F.B
    # Glowing electric indigo flecks sprinkled over flank
    turq_blue = '#3cb8f4'
    F.marks += [m_spot(B, u, t, 0.8, turq_blue) for u, t in scatter(12, .14, .80, .20, .76, seed=0.44, gap=0.08)]
    # Big rounded dorsal and anal edged in cyan
    d = dorsal(B, .20, .66, 4.6, 'round', col='#283642', lean=0.2, n=12, sig=True)
    d['band'] = [(lambda X, Y, B=B: Y > B.top(X) + 2.8, turq_blue)]
    a = anal(B, .16, .44, 4.2, 'round', col='#283642', sig=True)
    a['band'] = [(lambda X, Y, B=B: Y < B.bot(X) - 2.4, turq_blue)]
    c_fin = caudal(B, 'round', 6.0, col='#283642', sig=True)
    c_fin['band'] = [(lambda X, Y: X < -3.6, turq_blue)]
    F.fins += [c_fin, d, a, pelvic(B, .62, 3.2, col=turq_blue, sig=True), pectoral(B, .74, .60, 3.6, col='#5c748c')]
    return F

def blackbanded_sunfish():
    # 9. Blackbanded Sunfish: deep pearl disc, 5 bold vertical jet-black bands (band 1 through eye), scarlet front edge on pelvic & dorsal
    P = [(0, .32, -.32), (.10, .52, -.50), (.26, .88, -.84), (.44, 1.04, -.98), (.60, 1.02, -.96), (.74, .92, -.86), (.84, .74, -.64), (.92, .46, -.40), (.97, .22, -.24), (1, .04, -.14)]
    back  = ['#222426', '#383c40', '#565c62', '#7a828a', '#b4bcc4', '#e6ecf0']
    flank = ['#26282a', '#3e4246', '#5e646a', '#848c94', '#bec6ce', '#edf2f6']
    belly = ['#2a2c2e', '#42464a', '#62686e', '#889098', '#c4cacf', '#f0f4f6']
    F = Fish('blackbanded_sunfish', 24, 15.2, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=15, eye=(0.82, 0.34, 2, '#d43024'))
    B = F.B
    # 5 bold jet-black vertical bands
    blk = '#101214'
    F.marks += [m_bar(B, u, 2.2, 0, .96, blk) for u in (.16, .34, .52, .70, .86)]
    # Scarlet front edge on pelvic and dorsal
    scarlet = '#e02830'
    d = dorsal(B, .18, .70, 5.2, 'round', col='#5e646a', lean=0.2, n=14)
    d['band'] = [(lambda X, Y, B=B: (X > .62 * B.L) & (Y > B.top(X) + 1.8), scarlet)]
    a = anal(B, .14, .42, 4.4, 'round', col='#5e646a')
    pv = pelvic(B, .62, 3.6, col='#5e646a', sig=True)
    pv['band'] = [(lambda X, Y, B=B: X > .60 * B.L, scarlet)]
    F.fins += [caudal(B, 'round', 6.4, col='#7a828a'), d, a, pv, pectoral(B, .74, .58, 4.2, col='#b4bcc4')]
    return F

def bluespotted_sunfish():
    # 10. Bluespotted Sunfish: deep dark olive-green disc sprinkled with brilliant turquoise jewel spots, black ear flap, red eye
    P = [(0, .32, -.32), (.10, .52, -.50), (.26, .88, -.84), (.44, 1.04, -.98), (.60, 1.02, -.96), (.74, .92, -.86), (.84, .74, -.64), (.92, .46, -.40), (.97, .22, -.24), (1, .04, -.14)]
    back  = ['#142014', '#223422', '#365236', '#527a52', '#8ec08e', '#d2eed2']
    flank = ['#182618', '#283c28', '#3e5e3e', '#5c8a5c', '#98cc98', '#dcf4dc']
    belly = ['#202820', '#343e34', '#4e5a4e', '#707e70', '#adc0ad', '#e4eee4']
    F = Fish('bluespotted_sunfish', 24, 15.2, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=15, eye=(0.82, 0.34, 2, '#d42820'))
    B = F.B
    # Brilliant turquoise jewel spots across flank
    turq = '#2cd8d0'
    F.marks += [m_spot(B, u, t, 0.85, turq) for u, t in scatter(14, .12, .76, .18, .78, seed=0.52, gap=0.07)]
    # Black ear spot
    F.marks += [m_spot(B, .76, .38, 1.4, '#0e140e')]
    F.fins += [caudal(B, 'round', 6.4, col='#527a52'), dorsal(B, .18, .70, 5.0, 'round', col='#527a52', lean=0.2, n=14),
               anal(B, .14, .42, 4.4, 'round', col='#527a52'), pelvic(B, .62, 3.6, col='#707e70'),
               pectoral(B, .74, .58, 4.2, col='#707e70')]
    return F

def banded_killifish():
    # 11. Banded Killifish: slender surface killifish, flat back, 8-12 thin dark vertical bars on rear body, pearl belly, rear dorsal
    P = [(0, .32, -.32), (.10, .44, -.44), (.28, .72, -.72), (.48, .92, -.92), (.66, .98, -.96), (.80, .92, -.86), (.90, .74, -.60), (.96, .48, -.34), (1, .18, -.10)]
    back  = ['#1e2012', '#343820', '#545a34', '#7c844e', '#b8c084', '#eaf0c8']
    flank = ['#222416', '#3a3e26', '#5c623e', '#868e5c', '#c2cca0', '#ecf4d8']
    belly = ['#242620', '#3c4036', '#5c6254', '#828c78', '#becab4', '#eceee4']
    F = Fish('banded_killifish', 26, 7.8, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=22, eye=(0.84, 0.34, 2, '#d4c888'))
    B = F.B
    # 8-10 thin dark vertical bars on rear two thirds
    F.marks += [m_bar(B, u, 1.4, .06, .84, '#202414') for u in np_r(.12, .68, 8)]
    F.fins += [caudal(B, 'truncate', 5.6, col='#7c844e'),
               dorsal(B, .18, .34, 3.4, 'round', col='#7c844e', n=8),
               anal(B, .14, .36, 3.0, 'round', col='#becab4', n=9),
               pelvic(B, .52, 2.2, col='#becab4'), pectoral(B, .78, .60, 3.4, col='#becab4')]
    return F

def northern_redbelly_dace():
    # 12. Northern Redbelly Dace: small minnow, brass back, 2 dark longitudinal stripes (upper broken), glowing scarlet belly
    P = [(0, .30, -.30), (.10, .42, -.40), (.28, .74, -.70), (.46, .94, -.92), (.62, 1.0, -.94), (.76, .90, -.86), (.88, .68, -.60), (.96, .38, -.32), (1, .10, -.10)]
    back  = ['#221e10', '#3a341e', '#5a5232', '#82764a', '#baa874', '#ede2b8']
    flank = ['#262214', '#403a24', '#625a3a', '#8c8056', '#c4b684', '#f0e6c4']
    belly = ['#460808', '#741416', '#a62024', '#dc3238', '#f88288', '#fcd6d8'] # Glowing scarlet belly
    F = Fish('northern_redbelly_dace', 24, 8.4, P, make_bands(back, flank, belly, (0.36, 0.40), (0.74, 0.74)), tilt=24, eye=(0.82, 0.36, 2, '#d4c068'))
    B = F.B
    # Two dark stripes: lower continuous, upper broken into dashes toward head
    blk = '#14120a'
    F.marks += [m_stripe(B, .04, .90, [(.04, .50), (.90, .46)], 1.6, blk),
                m_stripe(B, .08, .54, [(.08, .36), (.54, .34)], 1.2, blk),
                m_dash(B, .56, .82, .34, 1.2, blk, period=2.4, on=1.4)]
    F.fins += [caudal(B, 'fork', 6.2, col='#82764a'), dorsal(B, .38, .58, 3.8, 'tri', col='#82764a', lean=0.6),
               anal(B, .20, .34, 2.8, 'tri', col='#baa874'), pelvic(B, .5, 2.4, col='#dc3238', sig=True),
               pectoral(B, .76, .66, 3.0, col='#baa874')]
    return F

def golden_shiner():
    # 13. Golden Shiner: deep compressed shiner, golden flank, sharply decurved lateral line, small upturned mouth, reddish anal
    P = [(0, .30, -.30), (.10, .46, -.44), (.28, .80, -.78), (.48, 1.0, -.98), (.65, 1.0, -.98), (.78, .88, -.86), (.90, .64, -.58), (.97, .34, -.28), (1, .08, -.10)]
    back  = ['#222010', '#3c381e', '#5e5832', '#867e48', '#baaeb0', '#eee6c4']
    flank = ['#281e04', '#463608', '#6e5610', '#9c7c1c', '#d2b040', '#f4e08c'] # Glowing gold flank
    belly = ['#26241a', '#3e3a2e', '#5e5a48', '#86826c', '#bebaa4', '#edeae0']
    F = Fish('golden_shiner', 32, 11.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=18, eye=(0.84, 0.38, 2, '#d8bc50'))
    B = F.B
    # Distinct decurved lateral line dipping low along lower flank
    F.marks += [m_stripe(B, .06, .90, [(.06, .48), (.40, .64), (.70, .58), (.90, .46)], 1.2, '#3c3210')]
    r_fin = '#c84432'
    F.fins += [caudal(B, 'deepfork', 8.2, col='#9c7c1c'), dorsal(B, .36, .56, 4.8, 'tri', col='#9c7c1c', lean=0.5),
               anal(B, .16, .34, 3.8, 'tri', col=r_fin, sig=True), pelvic(B, .5, 3.0, col=r_fin, sig=True),
               pectoral(B, .78, .66, 3.8, col='#bebaa4')]
    return F

def paradise_fish():
    # 14. Paradise Fish: legendary labyrinth fish, alternating indigo and crimson bars, dark gill spot ringed crimson, trailing tail filaments
    P = [(0, .32, -.32), (.10, .48, -.46), (.28, .82, -.80), (.48, 1.0, -.98), (.65, 1.0, -.96), (.78, .90, -.86), (.90, .68, -.62), (.97, .38, -.34), (1, .10, -.12)]
    back  = ['#141a24', '#202c3c', '#304258', '#44607e', '#7294b8', '#bad2ea']
    flank = ['#18202c', '#263446', '#384c64', '#4e6a8c', '#7ea2ca', '#c6dcf2']
    belly = ['#1c222a', '#2c3642', '#3e4c5c', '#54667a', '#8498ac', '#ccd8e4']
    F = Fish('paradise_fish', 30, 11.2, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=16, eye=(0.84, 0.36, 2, '#d43034'))
    B = F.B
    # Alternating vibrant indigo and crimson vertical bars
    crimson = '#c82838'; indigo = '#2c5898'
    for k, u in enumerate(np_r(.14, .76, 7)):
        col = crimson if k % 2 == 0 else indigo
        F.marks.append(m_bar(B, u, 2.2, .06, .90, col))
    # Dark opercular gill spot ringed with crimson
    F.marks += [m_spot(B, .78, .40, 1.6, crimson), m_spot(B, .78, .40, 1.0, '#101420')]
    # Long flowing dorsal and anal fins, forked caudal with trailing filament tips
    d = dorsal(B, .18, .64, 5.8, 'round', col=indigo, lean=0.3, n=16, sig=True)
    a = anal(B, .12, .48, 5.4, 'round', col=crimson, n=16, sig=True)
    tail = caudal(B, 'fork', 9.6, col=crimson, upper=1.4, lower=1.4, sig=True)
    F.fins += [tail, d, a, pelvic(B, .62, 5.0, col=crimson, sig=True), pectoral(B, .76, .60, 4.0, col='#7294b8')]
    return F

def frog_tadpole():
    # 15. Frog Tadpole: compact globular egg-shaped head/body with blunt rounded dome snout, flowing into slender muscular tail with translucent paddle fin fold
    P = [
        (0.00, .14, -.14),
        (0.14, .18, -.18),
        (0.32, .24, -.24),
        (0.46, .32, -.32),
        (0.54, .68, -.70),
        (0.66, 1.0, -.98),
        (0.78, 1.0, -.98),
        (0.90, .88, -.84),
        (0.97, .65, -.60),
        (1.00, .38, -.35)   # blunt dome cap (no pointy snout)
    ]
    back  = ['#1e160e', '#34261b', '#523e2d', '#765c44', '#ac9074', '#e2d0ba']
    flank = ['#221a12', '#3a2b1e', '#5a4634', '#806850', '#b8a288', '#e8dccf']
    belly = ['#282018', '#423428', '#645343', '#8c7a68', '#c4b6a4', '#eee6dc']
    bands = [(0.35, 0.40, back), (0.78, 0.82, flank), (1.01, 1.01, belly)]
    F = Fish('frog_tadpole', 19, 9.2, P, bands, tilt=4, eye=(0.78, 0.28, 2, '#d0bc6c'))
    B = F.B
    # Soft speckling on round head-body
    F.marks += [m_spot(B, u, t, 0.65, '#16100a') for u, t in scatter(7, .58, .92, .24, .76, seed=0.45, gap=0.08)]
    F.marks += [m_spot(B, u, t, 0.55, '#e2d0ba') for u, t in scatter(5, .62, .90, .30, .70, seed=0.82, gap=0.09)]
    # Continuous paddle tail fin fold (rounded paddle, no rayed spikes)
    df = dorsal(B, .0, .52, 2.4, 'flat', col='#b8a288', lean=0.0, n=20)
    af = anal(B, .0, .50, 2.0, 'flat', col='#b8a288', lean=0.0, n=16)
    cf = caudal(B, 'round', 2.8, spread=5.6, col='#b8a288')
    F.fins += [cf, df, af]
    return F

SCENE = {
    'european_bitterling': dict(band=(60, 220), speed=20, fps=10, crowd=45),
    'rosy_bitterling': dict(band=(60, 220), speed=20, fps=10, crowd=45),
    'sunbleak': dict(band=(0, 110), speed=30, fps=11, crowd=40),
    'medaka': dict(band=(0, 90), speed=22, fps=10, crowd=40),
    'topmouth_gudgeon': dict(band=(80, 230), speed=24, fps=10, crowd=45),
    'three_spined_stickleback': dict(band=(60, 230), speed=20, fps=10, crowd=45, rest=(0.8, 2.5)),
    'ninespine_stickleback': dict(band=(100, 240), speed=18, fps=10, crowd=40, rest=(0.8, 2.5)),
    'okefenokee_pygmy_sunfish': dict(band=(150, 250), speed=10, fps=8, crowd=35, rest=(1.5, 4.0)),
    'blackbanded_sunfish': dict(band=(100, 230), speed=14, fps=8, crowd=50, rest=(1.0, 3.0)),
    'bluespotted_sunfish': dict(band=(110, 240), speed=14, fps=8, crowd=50, rest=(1.0, 3.0)),
    'banded_killifish': dict(band=(4, 120), speed=22, fps=9, crowd=50),
    'northern_redbelly_dace': dict(band=(40, 200), speed=26, fps=10, crowd=45),
    'golden_shiner': dict(band=(30, 190), speed=26, fps=9, crowd=60),
    'paradise_fish': dict(band=(0, 150), speed=16, fps=8, crowd=55, rest=(1.0, 3.0)),
    'frog_tadpole': dict(band=(120, 256), speed=12, fps=10, crowd=40, rest=(1.0, 3.0)),
}
