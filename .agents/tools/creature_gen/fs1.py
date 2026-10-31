"""Forest Stream batch 1 - small minnows, topminnow and darters, each defined from its species name only.
Redesigned Nov 2026: 100% unique biological profiles (P per species), clean cel-shading (PILOT_DITH=0.0),
soft sel-out outlines (0.28-0.38) and vibrant stream colors."""
import numpy as np
import pal; pal.use("fs")
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from pal import ramp, FAM, fc
from v3h import m_hline, scatter, fin_spots
from sp1 import bands, np_r

ALL = ['blacknose_dace', 'longnose_dace', 'southern_redbelly_dace', 'rosyside_dace', 'warpaint_shiner', 'saffron_shiner', 'rosyface_shiner',
       'northern_studfish', 'central_mudminnow', 'rainbow_darter', 'greenside_darter', 'redline_darter', 'tangerine_darter', 'fantail_darter', 'tessellated_darter']

def make_bands(back, flank, belly, b1=(0.34, 0.38), b2=(0.84, 0.84)):
    return [(b1[0], b1[1], back), (b2[0], b2[1], flank), (1.01, 1.01, belly)]

def low(F, k=0.3):
    F.tone0 += k
    return F

def blacknose_dace():
    # set: slender riffle minnow / arched nape, blunt down-curved snout / bold BLACK BAND from snout through eye to tail /
    # tangerine breeding stripe under the band / clear olive fins, forked tail
    P = [(0, .30, -.30), (.1, .40, -.38), (.28, .70, -.66), (.45, .90, -.86), (.6, 1.0, -.92), (.76, .90, -.86), (.88, .68, -.60), (.96, .38, -.34), (1, .06, -.10)]
    back = ['#1e2612', '#34401e', '#526432', '#78904c', '#b6caa0', '#e4eed8']
    flank = ['#222a18', '#384628', '#586c42', '#829a66', '#c0d4a8', '#edf4e4']
    belly = ['#282620', '#444036', '#666052', '#928a76', '#cfc8b6', '#f2eee4']
    F = Fish('blacknose_dace', 24, 8.2, P, make_bands(back, flank, belly, (0.36, 0.40), (0.84, 0.84)), tilt=24, eye=(0.82, 0.40, 2, '#d8ba60'))
    B = F.B
    F.marks += [m_stripe(B, 0, 1.0, [(0, .48), (.5, .50), (1, .48)], 1.8, '#12160c')]
    tangerine = ['#5c200e', '#883216', '#b84a22', '#e26e38', '#f8aa7c', '#fce2d0']
    F.patches.append((lambda X, Y, U, T: (T > .58) & (T < .76) & (U > .12) & (U < .84), tangerine))
    F.fins += [caudal(B, 'fork', 6.4, col='#78904c'), dorsal(B, .38, .58, 3.8, 'tri', col='#78904c', lean=0.6),
               anal(B, .2, .34, 2.8, 'tri', col='#cfc8b6'), pelvic(B, .5, 2.4, col='#e26e38', sig=True),
               pectoral(B, .76, .66, 3.0, col='#cfc8b6')]
    return F

def longnose_dace():
    # set: cylindrical riffle dweller with a fleshy bulbous SNOUT overhanging subterminal mouth / mottled olive-copper back /
    # red lips and pelvic blush / big paddle pectorals holding the bottom
    P = [(0, .32, -.32), (.1, .42, -.38), (.28, .74, -.68), (.45, .92, -.82), (.6, 1.0, -.86), (.78, .90, -.80), (.90, .70, -.54), (.97, .50, -.26), (1, .28, -.04)]
    back = ['#242010', '#40381e', '#645632', '#8e7c4c', '#caa876', '#f0deb6']
    flank = ['#2a1e14', '#483424', '#705238', '#9e7652', '#d2aa84', '#f2d6bc']
    belly = ['#262420', '#423e38', '#645e54', '#90887a', '#cdc6b8', '#f2ece2']
    F = Fish('longnose_dace', 26, 8.2, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=20, eye=(0.80, 0.34, 2, '#c8a860'))
    B = F.B
    F.marks += [m_spot(B, u, t, 0.9, '#241a10', aspect=1.2) for u, t in scatter(6, .1, .78, .2, .58, seed=0.29, gap=0.1)]
    F.marks += [m_spot(B, .98, .68, 0.8, '#c64a38')]
    F.fins += [caudal(B, 'fork', 6.2, col='#8e7c4c'), dorsal(B, .36, .56, 3.6, 'tri', col='#8e7c4c', lean=0.6),
               anal(B, .2, .34, 2.6, 'tri', col='#9e7652'), pelvic(B, .5, 2.6, col='#c64a38', sig=True),
               pectoral(B, .76, .70, 4.0, width=0.65, col='#9e7652')]
    return F

def southern_redbelly_dace():
    # set: plump deep-bellied minnow / TWO BLACK STRIPES split by a glowing cream-gold line / SCARLET belly /
    # yellow-gold fins with red-tinted pelvics
    P = [(0, .32, -.32), (.1, .44, -.42), (.28, .76, -.76), (.45, .96, -.98), (.6, 1.0, -1.02), (.75, .92, -.92), (.86, .70, -.68), (.95, .42, -.40), (1, .14, -.14)]
    back = ['#1a2412', '#2c3e1e', '#466030', '#688c48', '#a8caa8', '#def0de']
    flank = ['#302610', '#50401c', '#7a622c', '#ad8e42', '#e0c678', '#faf0c0']
    belly = ['#420a06', '#6e140c', '#a22014', '#dc3424', '#f67262', '#fad0ca']
    F = Fish('southern_redbelly_dace', 24, 9.0, P, make_bands(back, flank, belly, (0.34, 0.38), (0.70, 0.70)), tilt=24, eye=(0.82, 0.38, 2, '#d8aa50'))
    B = F.B
    F.marks += [m_stripe(B, .06, .90, [(.06, .34), (.90, .32)], 1.1, '#121608')]
    F.marks += [m_stripe(B, 0, 1.0, [(0, .58), (1, .56)], 1.8, '#121608')]
    F.marks += [m_stripe(B, .06, .90, [(.06, .45), (.90, .44)], 1.0, '#faecc0')]
    ylw = '#f4ca3c'
    F.fins += [caudal(B, 'fork', 6.2, col=ylw, sig=True), dorsal(B, .38, .58, 3.8, 'tri', col=ylw, sig=True, lean=0.6),
               anal(B, .2, .34, 2.6, 'tri', col='#dc3424', sig=True), pelvic(B, .5, 2.4, col='#dc3424', sig=True),
               pectoral(B, .76, .66, 3.0, col=ylw)]
    return F

def rosyside_dace():
    # set: deep compressed big-mouthed dace with projecting lower jaw / river-green back, pool-teal silver /
    # glowing CARMINE-ROSE lower flank patch / dusky lateral stripe
    P = [(0, .32, -.32), (.1, .44, -.42), (.28, .80, -.78), (.46, 1.0, -.98), (.62, 1.0, -1.0), (.76, .90, -.90), (.88, .70, -.68), (.95, .44, -.44), (1, .20, -.18)]
    back = ['#142a1c', '#244830', '#3a6c4c', '#5a986e', '#9ed2b0', '#dbf2e4']
    flank = ['#162a26', '#264842', '#3e6c64', '#5e988e', '#9ed0c6', '#dcf0ec']
    belly = ['#242624', '#3c403c', '#5a605a', '#848c84', '#c0c8c0', '#eef2ee']
    F = Fish('rosyside_dace', 25, 10.2, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=24, eye=(0.82, 0.36, 2, '#d0b870'))
    B = F.B
    rose = ['#4a0e1c', '#761a2e', '#ac2c44', '#dc4a66', '#f68ea4', '#fce0e8']
    F.patches.append((lambda X, Y, U, T: (T > .54) & (T < .86) & (U > .26) & (U < .78), rose))
    F.marks += [m_stripe(B, .04, .86, .48, 1.4, '#1c3428')]
    F.fins += [caudal(B, 'fork', 6.6, col='#5e988e'), dorsal(B, .38, .58, 4.2, 'tri', col='#5e988e', lean=0.6),
               anal(B, .2, .34, 3.0, 'tri', col='#dc4a66', sig=True), pelvic(B, .5, 2.6, col='#dc4a66', sig=True),
               pectoral(B, .76, .66, 3.2, col='#9ed0c6')]
    return F

def warpaint_shiner():
    # set: deep slabsided shiner / WAR PAINT red crescent on opercle and red snout / black scapular bar /
    # dorsal crossed by bold black band / dark tail margin
    P = [(0, .34, -.34), (.1, .48, -.44), (.28, .84, -.80), (.46, 1.02, -.96), (.62, 1.0, -.96), (.76, .88, -.84), (.88, .66, -.62), (.95, .38, -.38), (1, .10, -.12)]
    back = ['#162c1e', '#264a34', '#3e7050', '#5e9c72', '#a0d4b4', '#dcf2e6']
    flank = ['#182e2a', '#284e46', '#42746a', '#66a296', '#a4d6cc', '#def4ee']
    belly = ['#242626', '#3e4242', '#5e6464', '#868e8e', '#c4cccc', '#eef4f4']
    F = Fish('warpaint_shiner', 26, 10.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=24, eye=(0.82, 0.36, 2, '#d0cca8'))
    B = F.B; red = '#d82820'; blk = '#101412'
    F.marks += [m_stripe(B, .78, .88, [(.78, .26), (.88, .30)], 1.8, red)]
    F.marks += [m_spot(B, .99, .42, 1.1, red)]
    F.marks += [m_bar(B, .72, 1.8, .12, .88, blk, lean=0.18)]
    d = dorsal(B, .38, .58, 4.8, 'tri', col='#66a296', lean=0.6)
    d['band'] = [(lambda X, Y, B=B: (Y > B.top(X) + 2.0) & (Y < B.top(X) + 3.6), blk)]
    t = caudal(B, 'fork', 7.0, col='#66a296')
    t['band'] = [(lambda X, Y: X < -5.4, '#244834')]
    F.fins += [t, d, anal(B, .2, .34, 3.2, 'tri', col='#66a296'), pelvic(B, .5, 2.8, col='#c4cccc'),
               pectoral(B, .76, .66, 3.4, col='#c4cccc')]
    return F

def saffron_shiner():
    # set: glowing SAFFRON RUBY-RED breeding body / dark dorsal ridge / dusky lateral stripe ending in dark tail spot /
    # scarlet-orange fins
    P = [(0, .30, -.30), (.1, .40, -.38), (.28, .74, -.70), (.45, .94, -.90), (.6, 1.0, -.92), (.75, .88, -.84), (.87, .66, -.58), (.95, .38, -.34), (1, .10, -.10)]
    back = ['#281e08', '#463410', '#6e521c', '#9c762c', '#d2b066', '#f6e4b2']
    flank = ['#440c06', '#72180e', '#aa2a1a', '#e24832', '#f68472', '#fcd2cc']
    belly = ['#421a08', '#6e2e12', '#a24820', '#d86c38', '#f6a47a', '#fcdec8']
    F = Fish('saffron_shiner', 24, 8.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.84, 0.84)), tilt=25, eye=(0.82, 0.38, 2, '#e0b860'))
    B = F.B; s_red = '#e24832'
    F.marks += [m_stripe(B, .04, .88, .46, 1.3, '#321008'), m_spot(B, .03, .48, 1.2, '#180602')]
    F.fins += [caudal(B, 'fork', 6.4, col=s_red, sig=True), dorsal(B, .38, .58, 4.0, 'tri', col=s_red, sig=True, lean=0.6),
               anal(B, .2, .34, 3.0, 'tri', col=s_red, sig=True), pelvic(B, .5, 2.6, col='#f67840', sig=True),
               pectoral(B, .76, .66, 3.2, col='#f68472', sig=True)]
    return F

def rosyface_shiner():
    # set: slender pointed glassy minnow / translucent pool-teal silver / ROSY-PINK head and snout blush /
    # thin dark lateral line / clear teal fins
    P = [(0, .28, -.28), (.1, .38, -.34), (.28, .68, -.64), (.46, .90, -.86), (.62, .96, -.90), (.78, .86, -.78), (.89, .64, -.52), (.96, .34, -.28), (1, .08, -.08)]
    back = ['#122418', '#223e2a', '#386042', '#588862', '#9ec2a8', '#dcf0e4']
    flank = ['#142422', '#243e3a', '#3a605a', '#5a8880', '#9ec4bc', '#dcf0ec']
    belly = ['#222424', '#383c3c', '#565c5c', '#808888', '#bcc4c4', '#ecf2f2']
    F = Fish('rosyface_shiner', 25, 7.6, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=24, eye=(0.82, 0.36, 2, '#d8d0b0'))
    B = F.B
    rose_head = ['#48101e', '#721c32', '#a62e4a', '#d84e70', '#f48ea6', '#fcdce4']
    F.patches.append((lambda X, Y, U, T: (U > .76) & (T > .10) & (T < .82), rose_head))
    F.marks += [m_stripe(B, .04, .78, .48, 1.0, '#3a605a'), m_stripe(B, .10, .76, .04, 1.0, '#223e2a')]
    F.fins += [caudal(B, 'fork', 6.4, col='#5a8880'), dorsal(B, .38, .58, 3.8, 'tri', col='#5a8880', lean=0.6),
               anal(B, .2, .34, 2.8, 'tri', col='#5a8880'), pelvic(B, .5, 2.4, col='#bcc4c4'),
               pectoral(B, .76, .66, 3.0, col='#bcc4c4')]
    return F

def northern_studfish():
    # set: robust flat-headed topminnow / upturned mouth / longitudinal CHAINS of rust-red spots /
    # amber fins with broad black tail margin
    P = [(0, .38, -.38), (.1, .50, -.48), (.3, .80, -.82), (.5, .96, -1.0), (.68, .96, -.96), (.82, .86, -.80), (.92, .64, -.54), (.97, .42, -.28), (1, .22, -.06)]
    back = ['#122824', '#20443e', '#366860', '#549086', '#94c6bc', '#d8f0ea']
    flank = ['#142a26', '#224842', '#386e66', '#58988e', '#9acac0', '#dcf0ea']
    belly = ['#24241e', '#3c3c32', '#5a5a4c', '#848472', '#bebeae', '#eeeede']
    F = Fish('northern_studfish', 27, 9.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=22, eye=(0.82, 0.32, 2, '#d0caa0'))
    B = F.B; amb = '#df8432'; blk = '#1a0e08'
    F.marks += [m_spot(B, u, t, 0.85, '#b83822') for t, us in ((.38, np_r(.12, .68, 6)), (.54, np_r(.14, .64, 6)), (.70, np_r(.18, .60, 5))) for u in us]
    t = caudal(B, 'truncate', 6.2, col=amb, sig=True)
    t['band'] = [(lambda X, Y: X < -4.8, blk)]
    d = dorsal(B, .22, .40, 4.0, 'round', col=amb, sig=True, lean=0.4)
    d['band'] = [(lambda X, Y, B=B: Y > B.top(X) + 2.8, blk)]
    F.fins += [t, d, anal(B, .18, .38, 3.6, 'round', col=amb, sig=True), pelvic(B, .5, 2.5, col='#e69c52', sig=True),
               pectoral(B, .76, .60, 3.4, col='#bebeae')]
    return F

def central_mudminnow():
    # set: heavy cylindrical blunt ambush fish / deep peduncle / bold black caudal base bar /
    # dark moss-olive with subtle vertical mottles / paddle fins
    P = [(0, .46, -.46), (.1, .58, -.58), (.3, .86, -.88), (.5, 1.0, -1.0), (.70, 1.0, -.98), (.84, .88, -.86), (.93, .66, -.62), (.98, .40, -.36), (1, .14, -.14)]
    back = ['#181e0e', '#2a341a', '#42522a', '#627840', '#9eb27c', '#dce8c8']
    flank = ['#1c2012', '#303820', '#4a5634', '#6c7c4e', '#a4b486', '#dee6ca']
    belly = ['#20221a', '#34382c', '#4e5444', '#747c66', '#aeb49e', '#e4e8dc']
    F = Fish('central_mudminnow', 25, 9.4, P, make_bands(back, flank, belly, (0.40, 0.44), (0.86, 0.86)), tilt=20, eye=(0.82, 0.36, 2, '#caa658'))
    B = F.B
    F.marks += [m_bar(B, .03, 2.4, .04, .96, '#101408')]
    F.marks += [m_bar(B, u, 1.8, .12, .84, '#242c16') for u in (.26, .45, .64)]
    F.fins += [caudal(B, 'round', 5.8, col='#627840'), dorsal(B, .2, .4, 3.6, 'round', col='#627840', n=9),
               anal(B, .2, .34, 3.2, 'round', col='#6c7c4e'), pelvic(B, .5, 2.4, col='#6c7c4e'),
               pectoral(B, .78, .58, 3.4, col='#aeb49e')]
    return F

def rainbow_darter():
    # set: compact muscular darter, steep blunt forehead / TURQUOISE bars alternating with fiery red saddles /
    # spiny dorsal banded turquoise & red / turquoise anal fin
    P = [(0, .32, -.32), (.1, .44, -.40), (.3, .78, -.74), (.5, .98, -.88), (.68, 1.0, -.92), (.82, .88, -.82), (.92, .64, -.58), (.97, .38, -.32), (1, .12, -.12)]
    back = ['#1c2210', '#303a1c', '#4a582c', '#6c8042', '#a6bc7c', '#e0ecc8']
    flank = ['#30160a', '#542614', '#823e20', '#ba5e32', '#e68e60', '#fad0ba']
    belly = ['#380e08', '#601a10', '#922a1c', '#cc4230', '#f07866', '#fcd2ca']
    F = Fish('rainbow_darter', 23, 8.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=22, eye=(0.80, 0.34, 2, '#d4ae58'))
    B = F.B; turq = '#0da8a4'; o_red = '#cc4230'
    F.marks += [m_bar(B, u, 2.0, .32, .98, turq) for u in np_r(.14, .64, 4)]
    F.marks += [m_bar(B, u, 2.0, 0, .26, '#1e2410') for u in (.26, .50)]
    d1 = dorsal(B, .50, .68, 3.4, 'spiny', col=turq, lean=0.3, n=9, sig=True)
    d1['band'] = [(lambda X, Y, B=B: (Y > B.top(X) + 0.8) & (Y < B.top(X) + 2.2), o_red)]
    d2 = dorsal(B, .22, .46, 3.2, 'round', col='#ba5e32', lean=0.4, n=9)
    F.fins += [caudal(B, 'round', 5.6, col='#ba5e32'), d1, d2,
               anal(B, .22, .38, 2.8, 'round', col=turq, sig=True), pelvic(B, .62, 2.8, col=turq, sig=True),
               pectoral(B, .74, .52, 4.4, width=0.65, col='#e68e60')]
    return F

def greenside_darter():
    # set: large elongate darter with overhanging bulbous snout / 5-6 bold emerald-green "W"/"V" blotches /
    # bright green fins
    P = [(0, .32, -.32), (.1, .42, -.38), (.28, .76, -.68), (.48, .96, -.84), (.66, 1.0, -.88), (.82, .88, -.80), (.92, .68, -.56), (.97, .44, -.30), (1, .22, -.06)]
    back = ['#12281a', '#224630', '#386a4c', '#56966e', '#96ceb0', '#d8f0e2']
    flank = ['#182a18', '#2a482c', '#426c46', '#649a6a', '#a4d2aa', '#e0f2e4']
    belly = ['#1e261e', '#323e32', '#4c5c4c', '#728672', '#b0c2b0', '#e6eee6']
    F = Fish('greenside_darter', 27, 8.6, P, make_bands(back, flank, belly, (0.36, 0.40), (0.86, 0.86)), tilt=22, eye=(0.80, 0.32, 2, '#d0b460'))
    B = F.B; g_dark = '#10361c'; g_bright = '#48985c'
    F.marks += [m_poly(B, [(u - .045, .38), (u, .66), (u + .045, .38), (u + .02, .38), (u, .50), (u - .02, .38)], g_dark) for u in np_r(.18, .66, 5)]
    F.marks += [m_bar(B, u, 1.8, 0, .22, g_dark) for u in (.30, .54)]
    d1 = dorsal(B, .50, .70, 3.4, 'spiny', col=g_bright, lean=0.3, n=9, sig=True)
    d2 = dorsal(B, .22, .48, 3.4, 'round', col=g_bright, lean=0.4, n=9)
    F.fins += [caudal(B, 'round', 5.6, col=g_bright), d1, d2,
               anal(B, .22, .38, 2.8, 'round', col=g_bright), pelvic(B, .62, 2.8, col='#a4d2aa'),
               pectoral(B, .74, .52, 4.4, width=0.65, col=g_bright)]
    return F

def redline_darter():
    # set: sleek tapered darter with pointed snout / continuous crimson RED LINES along side /
    # dark cheek bars / rust-red fins
    P = [(0, .30, -.30), (.1, .40, -.38), (.28, .74, -.70), (.48, .96, -.86), (.66, 1.0, -.88), (.82, .84, -.78), (.92, .58, -.52), (.97, .32, -.28), (1, .08, -.08)]
    back = ['#241a10', '#402e1e', '#644a32', '#8e6c4c', '#caa680', '#f0dcbc']
    flank = ['#281e14', '#443424', '#68523c', '#927658', '#ceb090', '#f2e0cc']
    belly = ['#22201c', '#3a3630', '#56524a', '#7e786e', '#bcbaa8', '#ecece0']
    F = Fish('redline_darter', 23, 7.8, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=22, eye=(0.80, 0.34, 2, '#d2aa58'))
    B = F.B; r_line = '#c4281c'; blk = '#1c140a'
    F.marks += [m_hline(B, .10, .72, y, 1.0, r_line) for y in (1.0, -1.3)]
    F.marks += [m_spot(B, u, .52, 1.0, blk, aspect=1.2) for u in np_r(.18, .62, 4)]
    F.marks += [m_bar(B, .86, 1.0, .48, .92, blk, lean=0.6), m_bar(B, .91, 1.0, .48, .88, blk, lean=0.6)]
    d1 = dorsal(B, .50, .68, 3.2, 'spiny', col=r_line, lean=0.3, n=9, sig=True)
    d2 = dorsal(B, .22, .46, 3.2, 'round', col='#927658', lean=0.4, n=9)
    F.fins += [caudal(B, 'round', 5.6, col=r_line, sig=True), d1, d2,
               anal(B, .22, .38, 2.6, 'round', col=r_line, sig=True), pelvic(B, .62, 2.6, col=r_line, sig=True),
               pectoral(B, .74, .52, 4.0, width=0.6, col='#ceb090')]
    return F

def tangerine_darter():
    # set: large elegant darter with conical snout / moss back with dark saddles /
    # glowing TANGERINE-ORANGE lower body and fins / emarginate tail
    P = [(0, .30, -.30), (.1, .42, -.38), (.28, .74, -.68), (.48, .94, -.84), (.66, 1.0, -.88), (.80, .88, -.82), (.90, .66, -.58), (.96, .38, -.32), (1, .10, -.10)]
    back = ['#181e0c', '#2c3618', '#445426', '#667c3a', '#a2ba72', '#dcebc0']
    flank = ['#421a00', '#743000', '#ac4a00', '#e46800', '#ff9c3a', '#ffd28a']
    belly = ['#461800', '#782c00', '#b04200', '#eb5e00', '#ffa044', '#ffdc9e']
    F = Fish('tangerine_darter', 30, 9.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.70, 0.70)), tilt=20, eye=(0.82, 0.34, 2, '#e8be50'))
    B = F.B; tang = '#eb5e00'; blk = '#14180a'
    F.marks += [m_spot(B, u, .46, 1.3, blk, aspect=1.3) for u in np_r(.14, .78, 8)]
    F.marks += [m_bar(B, u, 1.8, 0, .30, blk) for u in (.24, .42, .60)]
    d1 = dorsal(B, .52, .72, 3.8, 'spiny', col=tang, lean=0.3, n=9, sig=True)
    d2 = dorsal(B, .24, .48, 3.6, 'round', col=tang, lean=0.4, n=9, sig=True)
    F.fins += [caudal(B, 'emarg', 6.6, col=tang, sig=True), d1, d2,
               anal(B, .20, .38, 3.2, 'round', col=tang, sig=True), pelvic(B, .60, 3.0, col=tang, sig=True),
               pectoral(B, .74, .54, 4.6, width=0.6, col='#ff9c3a')]
    return F

def fantail_darter():
    # set: flat-headed benthic darter / fleshy egg-knobs on spiny dorsal /
    # massive barred fan tail / soft vertical bars
    P = [(0, .36, -.36), (.1, .46, -.42), (.28, .76, -.70), (.48, .94, -.84), (.66, 1.0, -.86), (.82, .84, -.76), (.92, .54, -.48), (.97, .26, -.22), (1, .06, -.06)]
    back = ['#242016', '#3e3828', '#605840', '#887c5e', '#c4ba98', '#eee8d4']
    flank = ['#26221a', '#403a2e', '#625a4a', '#8c806c', '#c6baa6', '#eee6da']
    belly = ['#22201c', '#3a3832', '#56544c', '#7e7c72', '#babbb0', '#ecece4']
    F = Fish('fantail_darter', 24, 7.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=22, eye=(0.80, 0.28, 2, '#c8b468'))
    B = F.B; brn = '#2a2418'; knob_col = '#e8b838'
    F.marks += [m_bar(B, u, 1.6, .18, .86, brn) for u in (.20, .32, .44, .56, .68)]
    d1 = dorsal(B, .50, .68, 2.8, 'spiny', col='#887c5e', lean=0.3, n=8)
    d1['band'] = [(lambda X, Y, B=B: Y > B.top(X) + 1.6, knob_col)]
    d2 = dorsal(B, .22, .46, 3.2, 'round', col='#887c5e', lean=0.4, n=9)
    t = caudal(B, 'round', 6.6, col='#887c5e')
    t['band'] = [(lambda X, Y: ((X % 1.8) < 0.7) & (X < 0), brn)]
    F.fins += [t, d1, d2, anal(B, .22, .38, 2.6, 'round', col='#887c5e'),
               pelvic(B, .62, 2.4, col='#c6baa6'), pectoral(B, .74, .52, 4.4, width=0.65, col='#c6baa6')]
    return F

def tessellated_darter():
    # set: slender straw-sandy darter, high eyes / distinct 'X' and 'W' tessellation marks /
    # dark teardrop bar under eye / clear pale fins
    P = [(0, .28, -.28), (.1, .38, -.34), (.28, .72, -.66), (.48, .94, -.82), (.66, 1.0, -.86), (.82, .86, -.78), (.92, .60, -.50), (.97, .32, -.26), (1, .08, -.08)]
    back = ['#222216', '#3c3a28', '#5c5840', '#827c5e', '#bcb698', '#eae6d4']
    flank = ['#24241a', '#3e3e2e', '#5e5e4a', '#84846c', '#bebfa6', '#eceee0']
    belly = ['#202220', '#363836', '#525452', '#767876', '#b0b2b0', '#e4e6e4']
    F = Fish('tessellated_darter', 23, 7.4, P, make_bands(back, flank, belly, (0.34, 0.38), (0.86, 0.86)), tilt=22, eye=(0.80, 0.30, 2, '#d2c888'))
    B = F.B; tess = '#262418'
    for u in (.18, .30, .42, .54, .66):
        F.marks += [m_poly(B, [(u - .025, .44), (u + .025, .58), (u + .015, .58), (u - .035, .44)], tess),
                    m_poly(B, [(u - .025, .58), (u + .025, .44), (u + .035, .44), (u - .015, .58)], tess)]
    F.marks += [m_bar(B, .88, 1.0, .54, .94, tess, lean=0.3)]
    F.marks += [m_bar(B, u, 1.6, 0, .20, tess) for u in (.26, .48, .70)]
    d1 = dorsal(B, .50, .68, 3.0, 'spiny', col='#827c5e', lean=0.3, n=8)
    d2 = dorsal(B, .22, .46, 3.0, 'round', col='#827c5e', lean=0.4, n=9)
    F.fins += [caudal(B, 'round', 5.2, col='#827c5e'), d1, d2,
               anal(B, .22, .38, 2.4, 'round', col='#bebfa6'), pelvic(B, .62, 2.4, col='#bebfa6'),
               pectoral(B, .74, .52, 3.8, col='#bebfa6')]
    return F

SCENE = {
    'blacknose_dace': dict(band=(60, 220), speed=26, fps=10, crowd=45),
    'longnose_dace': dict(band=(170, 256), speed=22, fps=10, crowd=45, rest=(0.8, 2.5)),
    'southern_redbelly_dace': dict(band=(40, 200), speed=26, fps=10, crowd=45),
    'rosyside_dace': dict(band=(40, 200), speed=28, fps=10, crowd=50),
    'warpaint_shiner': dict(band=(30, 190), speed=28, fps=10, crowd=50),
    'saffron_shiner': dict(band=(40, 200), speed=28, fps=10, crowd=45),
    'rosyface_shiner': dict(band=(20, 170), speed=30, fps=10, crowd=45),
    'northern_studfish': dict(band=(4, 110), speed=22, fps=9, crowd=55),
    'central_mudminnow': dict(band=(170, 250), speed=14, fps=8, crowd=45, rest=(1.0, 3.0)),
    'rainbow_darter': dict(band=(200, 258), speed=14, fps=9, crowd=40, rest=(1.5, 4.0)),
    'greenside_darter': dict(band=(198, 258), speed=14, fps=9, crowd=45, rest=(1.5, 4.0)),
    'redline_darter': dict(band=(200, 258), speed=14, fps=9, crowd=40, rest=(1.5, 4.0)),
    'tangerine_darter': dict(band=(190, 256), speed=16, fps=9, crowd=45, rest=(1.2, 3.5)),
    'fantail_darter': dict(band=(204, 258), speed=12, fps=9, crowd=40, rest=(2.0, 5.0)),
    'tessellated_darter': dict(band=(204, 258), speed=12, fps=9, crowd=40, rest=(2.0, 5.0)),
}
