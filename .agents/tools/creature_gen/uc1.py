"""Underwater Cave batch 1 - small swimmers (soldier- and squirrelfish, bigeyes, sweepers, cardinalfish, comber, anthias, lionfish,
pearlfish); Style v5 cel-shading overhaul."""
import numpy as np
import swim
from swim import Fish, tooth, dorsal, anal, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from sp1 import bands, np_r
from tidy import tidy
import pal; pal.use('uc')
from pal import ramp

ALL = [
    'blackbar_soldierfish', 'longspine_squirrelfish', 'glasseye', 'red_bigeye',
    'glassy_sweeper', 'golden_sweeper', 'red_cardinalfish', 'sawcheek_cardinalfish',
    'painted_comber', 'swallowtail_seaperch', 'dwarf_lionfish', 'pearlfish'
]

# =============================================================================
# 1. BLACKBAR SOLDIERFISH (Myripristis jacobus) - 42x28
# Deep oval red body, large black eye, broad black vertical bar behind gill cover,
# bright red fins with snow-white leading edges.
# =============================================================================
def blackbar_soldierfish():
    P = [(0, .28, -.28), (.10, .44, -.42), (.28, .84, -.82), (.46, 1.0, -.98), (.62, 1.0, -.98), (.76, .90, -.88), (.88, .68, -.64), (.95, .42, -.40), (1, .16, -.16)]
    F = Fish('blackbar_soldierfish', 28, 13.0, P, bands('#a62822', '#d44834', '#f0b0a0', sig=('back', 'flank')), tilt=16, eye=(0.84, 0.40, 3, '#c83226'))
    B = F.B
    F.marks += [m_dash(B, .06, .74, t, .6, -1, 1.8, .8, off=k * .9) for k, t in enumerate((.24, .38, .52, .66))]
    F.marks += [m_bar(B, .75, 1.8, .0, .92, '#100c0c', lean=0.25)]
    fin_col = '#cc3c28'
    fins = [
        caudal(B, 'deepfork', 7.0, col=fin_col, sig=True),
        dorsal(B, .40, .72, 4.2, 'spiny', col=fin_col, lean=0.3, n=11, sig=True),
        dorsal(B, .20, .38, 3.8, 'tri', col=fin_col, lean=0.5, n=6, sig=True),
        anal(B, .18, .34, 3.8, 'tri', col=fin_col, lean=0.5, n=6, sig=True),
        pelvic(B, .64, 3.2, col=fin_col, sig=True),
        pectoral(B, .76, .60, 3.4, col='#e06050', sig=True)
    ]
    fins[1]['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 3.2, '#f6f4f2')]
    fins[2]['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.8, '#f6f4f2')]
    fins[3]['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.8, '#f6f4f2')]
    fins[4]['band'] = [(lambda X, Y, B=B: Y < B.bot(np.clip(X, 0, B.L)) - 2.4, '#f6f4f2')]
    F.fins += fins
    F.mouth = (.56, 1.0)
    return F

# =============================================================================
# 2. LONGSPINE SQUIRRELFISH (Holocentrus rufus) - 46x28
# Tapered snout, strong preopercular spine, alternating scarlet and silver-white
# horizontal stripes, asymmetrical tail with longer upper lobe.
# =============================================================================
def longspine_squirrelfish():
    P = [(0, .28, -.28), (.10, .42, -.40), (.28, .80, -.76), (.46, .98, -.94), (.62, 1.0, -.96), (.76, .90, -.88), (.88, .68, -.64), (.95, .42, -.40), (1, .14, -.18)]
    F = Fish('longspine_squirrelfish', 32, 11.6, P, bands('#b42e24', '#dc563e', '#f2d4c8', sig=('back', 'flank')), tilt=15, eye=(0.84, 0.40, 3, '#c83226'))
    B = F.B
    F.marks += [m_stripe(B, .04, .82, t, .7, '#f4ece4') for t in (.28, .44, .60, .76)]
    fin_col = '#d8563e'
    fins = [
        caudal(B, 'deepfork', 7.6, col=fin_col, sig=True, upper=1.35, lower=0.95),
        dorsal(B, .40, .72, 4.2, 'spiny', col=fin_col, lean=0.3, n=11, sig=True),
        dorsal(B, .20, .38, 3.8, 'tri', col=fin_col, lean=0.5, n=6, sig=True),
        anal(B, .18, .34, 3.8, 'tri', col=fin_col, lean=0.5, n=6, sig=True),
        pelvic(B, .64, 3.2, col=fin_col, sig=True),
        pectoral(B, .76, .60, 3.4, col='#e07460', sig=True)
    ]
    fins[1]['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 3.0, '#f6f4f0')]
    F.fins += fins + [barbel(B, .76, .74, 2.8, 200, '#eeded4', thick=0.45)]
    F.mouth = (.56, 1.0)
    return F

# =============================================================================
# 3. GLASSEYE (Heteropriacanthus cruentatus) - 40x28
# Deep compressed body, giant reflective eye, mottled crimson with silver blotches,
# soft dorsal, anal and rounded-truncate tail covered in dark dot clusters.
# =============================================================================
def glasseye():
    P = [(0, .32, -.32), (.10, .48, -.46), (.28, .86, -.84), (.46, 1.0, -1.0), (.62, 1.0, -.98), (.76, .90, -.88), (.86, .72, -.70), (.94, .48, -.46), (1, .24, -.16)]
    F = Fish('glasseye', 28, 13.4, P, bands('#a23228', '#cc5c46', '#e8c0b4', sig=('back', 'flank')), tilt=15, eye=(0.84, 0.44, 3, '#d8a040'))
    B = F.B
    F.marks += [m_spot(B, u, t, 1.3, '#edd8ce') for u, t in ((.24, .30), (.44, .44), (.60, .28), (.34, .62), (.54, .68))]
    dots = [(lambda X, Y: (np.round(X * .9) + np.round(Y * .9)) % 3 == 0, '#561612')]
    fin_col = '#c45440'
    fins = [
        caudal(B, 'truncate', 5.8, col=fin_col, sig=True),
        dorsal(B, .42, .70, 3.8, 'spiny', col=fin_col, lean=0.3, n=10, sig=True),
        dorsal(B, .16, .42, 4.2, 'round', col=fin_col, n=9, sig=True),
        anal(B, .14, .42, 3.8, 'round', col=fin_col, n=9, sig=True),
        pelvic(B, .66, 4.4, col='#9e3626', sig=True),
        pectoral(B, .76, .60, 3.2, col='#d47a66')
    ]
    for f in (fins[0], fins[2], fins[3]): f['band'] = dots
    F.fins += fins
    F.mouth = (.3, 1.4)
    return F

# =============================================================================
# 4. RED BIGEYE (Priacanthus arenatus) - 44x26
# Streamlined oblong bright carmine body, huge golden-rimmed eye, long dusky pelvics,
# slightly emarginate tail.
# =============================================================================
def red_bigeye():
    P = [(0, .28, -.28), (.10, .42, -.40), (.28, .80, -.78), (.46, 1.0, -.96), (.62, 1.0, -.96), (.76, .90, -.88), (.86, .72, -.70), (.94, .48, -.44), (1, .22, -.14)]
    F = Fish('red_bigeye', 32, 11.4, P, bands('#a62620', '#d24c38', '#ec9684', sig=('back', 'flank', 'belly')), tilt=14, eye=(0.84, 0.44, 3, '#d8a040'))
    B = F.B
    F.marks += [m_dash(B, .06, .74, .50, .6, '#e89888', 2.0, 1.0)]
    fin_col = '#c64434'
    fins = [
        caudal(B, 'emarg', 6.0, col=fin_col, sig=True),
        dorsal(B, .42, .72, 3.0, 'spiny', col=fin_col, lean=0.3, n=10, sig=True),
        dorsal(B, .14, .42, 3.2, 'round', col=fin_col, n=9, sig=True),
        anal(B, .12, .42, 3.0, 'round', col=fin_col, n=9, sig=True),
        pelvic(B, .66, 4.8, col='#4c1c18'),
        pectoral(B, .78, .60, 3.0, col='#d46e5c')
    ]
    F.fins += fins
    F.mouth = (.3, 1.4)
    return F

# =============================================================================
# 5. GLASSY SWEEPER (Pempheris schomburgkii) - 40x26
# Deep keeled chest tapering sharply to slender peduncle (hatchet shape),
# translucent amber body, bold dark stripe along base of long anal fin.
# =============================================================================
def glassy_sweeper():
    P = [(0, .24, -.22), (.10, .34, -.36), (.28, .62, -.74), (.46, .84, -.98), (.62, .98, -1.0), (.74, 1.0, -.90), (.84, .88, -.70), (.92, .64, -.46), (1, .24, -.12)]
    F = Fish('glassy_sweeper', 28, 12.4, P, bands('#84522e', '#be7e4e', '#e4bc98'), tilt=14, eye=(0.84, 0.42, 3, '#d8c498'))
    B = F.B
    F.marks += [m_stripe(B, .06, .66, [(0, .82), (.66, .86)], 1.0, '#2e180c')]
    F.marks += [m_dash(B, .10, .76, .44, .6, '#e8c4a0', 1.8, .8)]
    fin_col = '#ba7e52'
    fins = [
        caudal(B, 'fork', 5.8, col=fin_col),
        dorsal(B, .52, .66, 4.2, 'tri', col=fin_col, lean=0.6, n=7),
        anal(B, .06, .62, 2.8, 'long', col='#c48a5c', n=18),
        pelvic(B, .70, 2.4, col='#cca076'),
        pectoral(B, .78, .56, 3.0, col='#d8b088')
    ]
    F.fins += fins
    F.mouth = (.4, 1.0)
    return F

# =============================================================================
# 6. GOLDEN SWEEPER (Parapriacanthus ransonneti) - 32x22
# Small translucent sweeper, radiant golden-yellow head/breast shading to clear glass-pink body.
# =============================================================================
def golden_sweeper():
    P = [(0, .24, -.22), (.10, .34, -.36), (.30, .68, -.78), (.50, .90, -.98), (.66, 1.0, -.96), (.78, .94, -.82), (.88, .74, -.60), (.95, .46, -.34), (1, .18, -.10)]
    F = Fish('golden_sweeper', 22, 8.0, P, bands('#c49436', '#e4ba5e', '#ecd0a4', sig=('back', 'flank')), tilt=18, eye=(0.84, 0.42, 2, '#e0d8c0'))
    B = F.B
    F.marks += [m_region(B, .0, .50, .20, 1.0, '#e4c0b0')]
    F.marks += [m_stripe(B, .04, .80, .42, .6, '#7e5a2c')]
    fin_col = '#d8bc7e'
    fins = [
        caudal(B, 'fork', 4.6, col=fin_col),
        dorsal(B, .50, .62, 2.8, 'tri', col=fin_col, lean=0.5, n=5),
        anal(B, .08, .50, 2.0, 'long', col='#e0c890', n=12),
        pelvic(B, .66, 1.8, col='#e6d09c'),
        pectoral(B, .78, .56, 2.2, col='#eed8aa')
    ]
    F.fins += fins
    F.mouth = (.4, .8)
    return F

# =============================================================================
# 7. RED CARDINALFISH (Apogon imberbis) - 34x22
# Chunky vermilion body, two clean white parallel eye stripes, dark caudal spot.
# =============================================================================
def red_cardinalfish():
    P = [(0, .30, -.30), (.10, .44, -.44), (.30, .82, -.82), (.50, 1.0, -.98), (.66, 1.0, -.96), (.80, .88, -.84), (.90, .68, -.62), (.96, .42, -.38), (1, .16, -.14)]
    F = Fish('red_cardinalfish', 22, 9.0, P, bands('#b43022', '#dc5638', '#ee987c', sig=('back', 'flank', 'belly')), tilt=17, eye=(0.84, 0.40, 3, '#f2e4c8'))
    B = F.B
    F.marks += [m_spot(B, .05, .50, .9, '#3a100c')]
    F.marks += [m_stripe(B, .84, .99, .28, .5, '#faf6f0'), m_stripe(B, .84, .99, .52, .5, '#faf6f0')]
    fin_col = '#d4543a'
    fins = [
        caudal(B, 'emarg', 5.0, col=fin_col, sig=True),
        dorsal(B, .52, .66, 3.2, 'tri', col=fin_col, lean=0.3, n=6, sig=True),
        dorsal(B, .24, .40, 3.0, 'tri', col=fin_col, lean=0.4, n=6, sig=True),
        anal(B, .20, .36, 2.6, 'tri', col=fin_col, n=6, sig=True),
        pelvic(B, .64, 2.4, col='#dc6850'),
        pectoral(B, .76, .56, 2.6, col='#e68470')
    ]
    F.fins += fins
    F.mouth = (.5, 1.6)
    return F

# =============================================================================
# 8. SAWCHEEK CARDINALFISH (Apogon quadrisquamatus) - 28x20
# Tiny, translucent pale salmon body, dusky horizontal eye stripe, small tail spot.
# =============================================================================
def sawcheek_cardinalfish():
    P = [(0, .30, -.30), (.10, .44, -.44), (.30, .80, -.80), (.50, .98, -.96), (.66, 1.0, -.96), (.80, .88, -.84), (.90, .66, -.60), (.96, .40, -.36), (1, .14, -.12)]
    F = Fish('sawcheek_cardinalfish', 18, 7.0, P, bands('#b06c5e', '#d89c8e', '#eed0c6'), tilt=18, eye=(0.84, 0.40, 2, '#e4d0c0'))
    B = F.B
    F.marks += [m_spot(B, .05, .50, .8, '#26120e')]
    F.marks += [m_stripe(B, .76, 1.0, [(.76, .40), (1.0, .36)], .7, '#5e2e26')]
    fin_col = '#d09888'
    fins = [
        caudal(B, 'emarg', 4.0, col=fin_col),
        dorsal(B, .52, .64, 2.6, 'tri', col=fin_col, lean=0.3, n=5),
        dorsal(B, .26, .40, 2.4, 'tri', col=fin_col, lean=0.4, n=5),
        anal(B, .22, .36, 2.0, 'tri', col=fin_col, n=5),
        pelvic(B, .64, 1.8, col='#dcaba0'),
        pectoral(B, .76, .56, 2.0, col='#e4b8ae')
    ]
    F.fins += fins
    F.mouth = (.5, 1.2)
    return F

# =============================================================================
# 9. PAINTED COMBER (Serranus scriba) - 42x24
# Perch-like comber with 5-6 dark vertical bars, glowing electric blue belly patch,
# head with blue & reddish maze scribbles.
# =============================================================================
def painted_comber():
    P = [(0, .30, -.30), (.10, .42, -.40), (.30, .80, -.76), (.48, .96, -.92), (.64, 1.0, -.94), (.78, .88, -.86), (.88, .68, -.66), (.95, .40, -.42), (1, .14, -.20)]
    F = Fish('painted_comber', 30, 9.6, P, bands('#7a4024', '#b87446', '#dec078'), tilt=14, eye=(0.85, 0.36, 2, '#d49842'))
    B = F.B
    F.marks += [m_bar(B, u, 1.8, .04, .72, '#381c10') for u in np_r(.14, .66, 5)]
    F.marks += [m_region(B, .46, .62, .70, .94, '#4c5ecc')]
    F.marks += [m_stripe(B, .82, 1.0, [(.82, t), (.88, t - .06), (.94, t + .04), (1.0, t)], .5, c)
                for t, c in ((.34, '#4a82d2'), (.50, '#b83c26'), (.66, '#4a82d2'))]
    fin_col = '#a86e42'
    fins = [
        caudal(B, 'truncate', 5.6, col=fin_col),
        dorsal(B, .44, .74, 3.0, 'spiny', col='#9c643a', lean=0.3, n=10),
        dorsal(B, .14, .44, 3.0, 'round', col=fin_col, n=9),
        anal(B, .14, .32, 2.6, 'round', col='#b87a4c', n=7),
        pelvic(B, .64, 2.6, col='#c89454'),
        pectoral(B, .78, .58, 3.0, col='#cca06a')
    ]
    F.fins += fins
    F.gill = (.78, .22, .85, 1.3)
    F.mouth = (.6, 1.6)
    return F

# =============================================================================
# 10. SWALLOWTAIL SEAPERCH (Anthias anthias) - 44x28
# Radiant magenta-pink body, deeply forked swallow tail with long upper and lower
# filament streamers, very long golden-tipped pelvic fins, golden head stripes.
# =============================================================================
def swallowtail_seaperch():
    P = [(0, .28, -.28), (.10, .42, -.40), (.28, .80, -.78), (.46, 1.0, -.96), (.62, 1.0, -.96), (.76, .88, -.86), (.87, .68, -.64), (.94, .42, -.38), (1, .14, -.16)]
    F = Fish('swallowtail_seaperch', 28, 10.6, P, bands('#a82e48', '#d64e6e', '#f29aa8', sig=('back', 'flank', 'belly')), tilt=15, eye=(0.84, 0.40, 2, '#e0b050'))
    B = F.B
    F.marks += [
        m_stripe(B, .80, 1.0, [(.80, .62), (1.0, .40)], .7, '#f4c442'),
        m_stripe(B, .78, .96, [(.78, .78), (.96, .66)], .6, '#f4c442')
    ]
    fin_col = '#ce4664'
    tail = caudal(B, 'deepfork', 8.6, col=fin_col, sig=True, upper=1.35, lower=1.35)
    fins = [
        tail,
        dorsal(B, .62, .70, 5.6, 'tri', col=fin_col, lean=0.8, n=4, sig=True),
        dorsal(B, .20, .62, 3.2, 'flat', col=fin_col, lean=0.3, n=14, sig=True),
        anal(B, .16, .34, 3.0, 'tri', col='#d85472', n=6, sig=True),
        pelvic(B, .64, 5.6, ang=-50, col='#f4c442', sig=True),
        pectoral(B, .78, .58, 2.8, col='#dc7890')
    ]
    F.fins += fins
    F.mouth = (.5, 1.0)
    return F

# =============================================================================
# 11. DWARF LIONFISH (Dendrochirus brachypterus) - 36x24
# Stocky armored body with alternating russet and cream bars, enormous fan-like
# zebra-banded pectoral fins, tall spiny dorsal, eye/chin tentacles.
# =============================================================================
def dwarf_lionfish():
    P = [(0, .30, -.30), (.10, .44, -.42), (.30, .80, -.78), (.50, .96, -.94), (.66, 1.0, -.96), (.80, .90, -.90), (.90, .72, -.72), (.96, .46, -.48), (1, .18, -.24)]
    F = Fish('dwarf_lionfish', 26, 10.6, P, bands('#6e2a1a', '#b45e3c', '#e4bc98'), tilt=13, eye=(0.84, 0.32, 2, '#d49442'))
    B = F.B
    F.marks += [m_bar(B, u, 1.4, 0, 1, '#3e160e', lean=0.3) for u in np_r(.08, .78, 7)]
    zebra_band = [(lambda X, Y: (np.round(np.hypot(X, Y) * .7) % 2) == 0, '#3e160e')]
    fin_col = '#b45e3c'
    pec = pectoral(B, .72, .60, 7.4, ang=20, width=0.85, col='#c87a56')
    pec['band'] = zebra_band
    d_spiny = dorsal(B, .34, .78, 5.6, 'spiny', col=fin_col, lean=0.3, n=12)
    d_spiny['band'] = zebra_band
    fins = [
        caudal(B, 'round', 5.2, col=fin_col),
        d_spiny,
        dorsal(B, .14, .34, 3.2, 'round', col=fin_col, n=6),
        anal(B, .14, .30, 2.8, 'round', col=fin_col, n=6),
        pec,
        pelvic(B, .66, 2.8, col='#c4704e'),
        barbel(B, .86, 0.0, 1.8, 80, '#dec0a0', thick=0.6),
        barbel(B, .96, 1.0, 1.2, -80, '#dec0a0', thick=0.6)
    ]
    F.fins += fins
    F.mouth = (.6, 1.4)
    return F

# =============================================================================
# 12. PEARLFISH (Carapus acus) - 40x16
# Highly elongated ribbon-like body, tapering to needle tail, translucent pearl body
# with internal silvery viscera and bronze dorsal speckling.
# =============================================================================
def pearlfish():
    P = [(0, .10, -.10), (.10, .34, -.34), (.30, .68, -.68), (.50, .90, -.90), (.70, 1.0, -1.0), (.84, 1.0, -.98), (.92, .82, -.78), (.97, .52, -.48), (1, .20, -.18)]
    F = Fish('pearlfish', 36, 5.8, P, bands('#b4a6a2', '#dcd4d0', '#eee8e6'), tilt=10, eye=(0.90, 0.40, 2, '#d0c8c6'))
    B = F.B
    F.marks += [m_stripe(B, .50, .86, .62, 1.2, '#c4c8d0')]
    F.marks += [m_spot(B, u, .12, .45, '#b86050') for u in np_r(.20, .80, 6)]
    fin_col = '#d0c8c4'
    fins = [
        dorsal(B, .0, .60, 1.6, 'flat', col=fin_col, n=20, lean=0.0),
        anal(B, .0, .80, 1.8, 'flat', col=fin_col, n=24, lean=0.0),
        pectoral(B, .84, .50, 2.0, col='#ded6d2')
    ]
    F.fins += fins
    F.mouth = (.56, 1.0)
    return F

SCENE = {
    'blackbar_soldierfish': dict(band=(80, 230), speed=12, fps=8, crowd=55, rest=(1.0, 3.0)),
    'longspine_squirrelfish': dict(band=(80, 230), speed=12, fps=8, crowd=60, rest=(1.0, 3.0)),
    'glasseye': dict(band=(100, 240), speed=10, fps=7, crowd=60, rest=(1.5, 4.0)),
    'red_bigeye': dict(band=(80, 230), speed=12, fps=8, crowd=60, rest=(1.0, 3.0)),
    'glassy_sweeper': dict(band=(40, 200), speed=16, fps=9, crowd=50),
    'golden_sweeper': dict(band=(30, 190), speed=18, fps=9, crowd=40),
    'red_cardinalfish': dict(band=(100, 240), speed=10, fps=8, crowd=45, rest=(1.5, 4.0)),
    'sawcheek_cardinalfish': dict(band=(100, 240), speed=10, fps=8, crowd=40, rest=(1.5, 4.0)),
    'painted_comber': dict(band=(150, 250), speed=14, fps=8, crowd=55, rest=(1.0, 3.0)),
    'swallowtail_seaperch': dict(band=(60, 220), speed=14, fps=8, crowd=55),
    'dwarf_lionfish': dict(band=(140, 245), speed=6, fps=6, crowd=60, rest=(2.0, 5.0)),
    'pearlfish': dict(band=(180, 250), speed=10, fps=7, crowd=50, rest=(1.5, 4.0)),
}
