"""Cold Seep batch 1 - true deep-sea fishes of the methane seeps (9 swimmers + 3 benthic bottom fish):
sablefish, northern cutthroat eel, giant cusk-eel, blacktail snailfish, giant grenadier,
ghost catshark, pointy-nosed blue chimaera, black swallower, stoplight loosejaw,
blob sculpin, pink sea toad, thorny skate.

Style v5 cel-shading - biologically authentic morphological redesign:
- Strictly eliminated artificial vertical symmetry / vertical mirror across all species.
- Fully grounded in real specimen observations (NOAA Ocean Explorer, MBARI, DFO Canada, iNaturalist).
- 100% static head/body for benthic crawlers.
"""
import math, numpy as np
from PIL import Image

import swim
from swim import Fish, dorsal, anal, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash, tooth
from sp1 import bands, np_r
from tidy import tidy
import pal; pal.use('sp')
from pal import ramp
from parts import Crawler, PartSwimmer, part, line, ell, cap

ALL = [
    'sablefish',
    'northern_cutthroat_eel',
    'giant_cusk_eel',
    'blacktail_snailfish',
    'giant_grenadier',
    'ghost_catshark',
    'pointy_nosed_blue_chimaera',
    'black_swallower',
    'stoplight_loosejaw',
    'blob_sculpin',
    'pink_sea_toad',
    'thorny_skate',
]

PH = [0, 1, 0, -1]

# =============================================================================
# 1. SABLEFISH (Anoplopoma fimbria) - Swimmer (56x28)
# Specimen: sleek torpedo body with heavy muscular nape/shoulder arching above,
# relatively flat belly anteriorly; 2 distinctly separated dorsal fins with a wide gap;
# anal fin ONLY below second dorsal; broad forked caudal with white fin rays.
# =============================================================================
def sablefish():
    # Asymmetric profile: muscular nape (top=1.0 at u=0.70), shallower flatter belly (bot=-0.70)
    P = [
        (0.00, .14, -.14),
        (0.15, .32, -.22),
        (0.35, .68, -.42),
        (0.55, .94, -.62),
        (0.70, 1.0, -.72),   # prominent muscular nape!
        (0.85, .72, -.58),
        (0.94, .42, -.30),
        (1.00, .10, -.08)
    ]
    back  = ['#161a22', '#222834', '#323c4c', '#465468', '#60728c', '#7e92ac']
    flank = ['#1c222c', '#2a3442', '#3e4c5e', '#54667e', '#7288a4', '#94aac6']
    belly = ['#242c38', '#364252', '#4c5c70', '#667a92', '#869cb6', '#a6bcda']
    
    # Eye placed high in dorsal half of head (t=0.32)
    F = Fish('sablefish', 44, 11.2, P, [(0.38, 0.42, back), (0.80, 0.80, flank), (1.01, 1.01, belly)], tilt=12, eye=(0.86, 0.32, 2, '#0c1016'))
    B = F.B
    
    # Silvery-blue lateral line canal
    F.marks += [m_stripe(B, .14, .82, .42, .7, '#94aac6')]
    # Natural countershading spots
    F.marks += [m_spot(B, u, t, 1.2, '#2a3442') for u, t in ((.35, .32), (.50, .36), (.65, .30), (.75, .38))]
    
    fin_col = '#3e4c5e'
    # Two separate dorsals with clear gap between u=0.46 and u=0.54
    # D1 (19-27 spines): starts behind operculum at u=0.54, ends at u=0.76
    # D2 (16-20 soft rays): starts at u=0.20, ends at u=0.46
    # Anal fin: originates slightly behind D2 at u=0.18, ends at u=0.38 (shorter and lower than D2!)
    F.fins += [
        caudal(B, 'deepfork', 8.2, col=fin_col, sig=True, upper=1.05, lower=0.92),
        dorsal(B, .54, .76, 5.0, 'spiny', col=fin_col, lean=0.35, n=12, sig=True),
        dorsal(B, .20, .46, 3.2, 'round', col=fin_col, lean=0.4, n=11, sig=True),
        anal(B, .18, .38, 2.4, 'tri', col=fin_col, lean=0.4, n=9, sig=True),
        pelvic(B, .70, 2.8, col='#869cb6', sig=True),
        pectoral(B, .78, .64, 4.2, col='#54667e', sig=True)
    ]
    # White fin ray edge accents
    F.fins[0]['band'] = [(lambda X, Y, B=B: (np.round(Y * 0.9) % 2 == 0) & (X < 0.08 * B.L), '#c8d8ec')]
    F.fins[2]['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 2.2, '#c8d8ec')]
    F.mouth = (.44, 1.0)
    return F

# =============================================================================
# 2. NORTHERN CUTTHROAT EEL (Synaphobranchus kaupii) - Swimmer (56x18)
# Specimen: very long slender eel; wedge-shaped head with straight dorsal slope to
# pointed snout; mouth cleft past eye; dark cutthroat gill slits converging under throat;
# anal fin starts FURTHER FORWARD and is TALLER than anterior dorsal fin!
# =============================================================================
def northern_cutthroat_eel():
    # Asymmetric profile: straight wedge head slope, ventral notch at throat gill slit
    P = [
        (0.00, .08, -.08),
        (0.15, .26, -.20),
        (0.35, .50, -.36),
        (0.60, .78, -.55),
        (0.80, .90, -.70),
        (0.88, .65, -.50),
        (0.95, .30, -.20),   # pointed wedge snout
        (1.00, .06, -.04)
    ]
    back  = ['#1a1a24', '#282834', '#3c3c4c', '#545468', '#72728a', '#9292ac']
    flank = ['#22222e', '#323240', '#48485a', '#626278', '#80809a', '#a0a0bc']
    belly = ['#1e1e28', '#2c2c38', '#404050', '#58586c', '#74748c', '#9494ac']
    
    # Eye placed high on snout (t=0.28)
    F = Fish('northern_cutthroat_eel', 50, 6.2, P, [(0.40, 0.44, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=8, eye=(0.88, 0.28, 2, '#4894d0'))
    B = F.B
    
    # Cleft mouth line extending far past eye
    F.marks += [m_stripe(B, .82, .99, .40, .7, '#0e0e14')]
    # Dark V-notch ventral cutthroat gill slits under throat
    F.marks += [m_bar(B, .82, 1.4, .75, 1.0, '#0a0a10', lean=-0.3)]
    # Reflective cyan eye iris
    F.marks += [m_spot(B, .88, .28, .7, '#0c2448')]
    
    fin_col = '#363646'
    # Dorsal fin starts far back (u=0.52); Anal fin starts forward at u=0.66 and is taller!
    F.fins += [
        caudal(B, 'round', 2.6, col=fin_col, sig=True),
        dorsal(B, .08, .52, 1.4, 'round', col=fin_col, n=20, sig=True),
        anal(B, .08, .66, 2.2, 'round', col=fin_col, n=24, sig=True),
        pectoral(B, .82, .56, 2.6, col='#626278', sig=True)
    ]
    F.mouth = (.40, 1.0)
    return F

# =============================================================================
# 3. GIANT CUSK-EEL (Spectrunculus grandis) - Swimmer (50x26)
# Specimen: heavy fleshy pinkish-fawn body; dorsal line arches into a huge convex nape hump;
# belly deep under chest then slanting up; snout fleshy and overhanging subterminal mouth;
# 2 thin jugular barbels hanging straight down from throat; dorsal starts near nape (u=0.72),
# anal fin starts much further back (u=0.48).
# =============================================================================
def giant_cusk_eel():
    # Asymmetric profile: massive dorsal hump, deep chest, tapering caudal
    P = [
        (0.00, .08, -.08),
        (0.18, .30, -.26),
        (0.38, .64, -.50),
        (0.58, .92, -.75),
        (0.74, 1.0, -.88),   # dorsal hump apex!
        (0.86, .85, -.75),
        (0.95, .48, -.40),   # fleshy overhanging snout
        (1.00, .14, -.12)
    ]
    back  = ['#42322e', '#624c46', '#886c64', '#b09088', '#d4b4ac', '#f0d6ce']
    flank = ['#54403a', '#785e56', '#a28278', '#caa89e', '#eac8be', '#fae2da']
    belly = ['#66504a', '#8e7068', '#b8968c', '#dec0b6', '#f6dcce', '#ffede6']
    
    # Eye placed high in head (t=0.36)
    F = Fish('giant_cusk_eel', 42, 11.8, P, [(0.40, 0.44, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.88, 0.36, 2, '#241a18'))
    B = F.B
    F.marks += [m_spot(B, u, t, 1.3, '#785e56') for u, t in ((.32, .30), (.48, .34), (.64, .28), (.74, .32))]
    
    fin_col = '#a28278'
    # Dorsal fin starts near nape (u=0.72); Anal fin starts much further back (u=0.48)!
    F.fins += [
        caudal(B, 'round', 3.6, col=fin_col, sig=True),
        dorsal(B, .10, .74, 3.6, 'round', col=fin_col, n=20, sig=True),
        anal(B, .10, .48, 2.6, 'round', col='#caa89e', n=14, sig=True),
        pectoral(B, .78, .62, 3.4, col='#b8968c', sig=True),
        barbel(B, .86, .90, 5.0, -90, '#dec0b6', thick=0.45),
        barbel(B, .89, .90, 5.4, -85, '#f6dcce', thick=0.45)
    ]
    F.mouth = (.40, 1.0)
    return F

# =============================================================================
# 4. BLACKTAIL SNAILFISH (Careproctus melanurus) - Swimmer (40x22)
# Specimen: gelatinous tadpole shape with bulbous rounded dorsal dome, flat ventral
# surface with suction disc, translucent bubblegum/peach-pink body, dramatic
# INTENSE JET-BLACK posterior 25%.
# =============================================================================
def blacktail_snailfish():
    # Asymmetric profile: massive rounded cranial dome, flat ventral base
    P = [
        (0.00, .08, -.08),
        (0.14, .22, -.18),
        (0.32, .48, -.36),
        (0.52, .80, -.58),
        (0.72, 1.0, -.72),   # high dorsal dome!
        (0.88, .88, -.65),   # flat suction disc base
        (0.96, .52, -.36),
        (1.00, .16, -.12)
    ]
    back  = ['#522a30', '#7a424a', '#a8606c', '#d28492', '#f0a8b4', '#ffc8d2']
    flank = ['#66343c', '#92505c', '#c27482', '#ea96a6', '#fdb8c4', '#ffdce4']
    belly = ['#763e46', '#a45c68', '#d48290', '#f4a6b6', '#ffc4d0', '#ffe6ee']
    
    # Eye placed high on dome (t=0.38)
    F = Fish('blacktail_snailfish', 30, 11.4, P, [(0.40, 0.44, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=12, eye=(0.86, 0.38, 2, '#180e12'))
    B = F.B
    # Dramatic jet-black rear quarter zone
    F.marks += [m_region(B, .00, .26, .00, 1.0, '#101014')]
    F.marks += [m_region(B, .26, .34, .00, 1.0, '#242028')]
    
    fin_col = '#ea96a6'
    # Dorsal begins at u=0.64; Anal begins at u=0.42!
    F.fins += [
        caudal(B, 'round', 5.0, col='#101014', sig=True),
        dorsal(B, .10, .64, 3.2, 'round', col=fin_col, n=16, sig=True),
        anal(B, .10, .42, 2.4, 'round', col=fin_col, n=12, sig=True),
        pectoral(B, .76, .68, 4.4, col='#fdb8c4', sig=True)
    ]
    F.fins[1]['band'] = [(lambda X, Y, B=B: X < 0.28 * B.L, '#101014')]
    F.fins[2]['band'] = [(lambda X, Y, B=B: X < 0.28 * B.L, '#101014')]
    F.mouth = (.44, 1.0)
    return F

# =============================================================================
# 5. GIANT GRENADIER (Albatrossia pectoralis) - Swimmer (58x28)
# Specimen: true rattail morphology: massive angular head with rostral ridge,
# then body tapers into an extraordinarily long whiptail (>60% of length)!
# Tall spiny D1, very low D2, but TALL PROMINENT ANAL FIN with long rays!
# =============================================================================
def giant_grenadier():
    # Asymmetric profile: angular macrourid head, tall D1 hump, long tapering whiptail
    P = [
        (0.00, .04, -.04),
        (0.12, .07, -.07),
        (0.24, .14, -.12),
        (0.40, .28, -.24),
        (0.55, .55, -.45),
        (0.70, .95, -.78),
        (0.82, 1.0, -.85),   # dorsal D1 hump apex!
        (0.92, .72, -.60),
        (0.98, .40, -.28),   # sharp rostral ridge overhanging mouth
        (1.00, .12, -.08)
    ]
    back  = ['#22201c', '#36322c', '#4e4840', '#6c645a', '#8e8478', '#b2a698']
    flank = ['#2c2824', '#423c34', '#5e564c', '#7e7468', '#a29688', '#c6baac']
    belly = ['#34302a', '#4c463c', '#6a6256', '#8c8274', '#b0a496', '#d4c8ba']
    
    # Massive luminous emerald-cyan eye placed high (t=0.38)
    F = Fish('giant_grenadier', 52, 12.0, P, [(0.40, 0.44, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.84, 0.38, 3, '#0eb094'))
    B = F.B
    # Rostral scute ridge and preopercular ridge
    F.marks += [m_stripe(B, .82, .98, .26, .7, '#36322c')]
    F.marks += [m_bar(B, .78, 1.2, .36, .85, '#22201c', lean=0.2)]
    F.marks += [m_spot(B, .84, .38, .9, '#042820')]
    
    fin_col = '#5e564c'
    # D1 is tall spiny triangular fin on the hump (h=6.2)
    # D2 is VERY LOW (h=1.2)
    # Anal fin is TALL and PROMINENT (h=2.8) - zero vertical mirror!
    F.fins += [
        caudal(B, 'round', 1.8, col=fin_col, sig=True),
        dorsal(B, .68, .80, 6.2, 'spiny', col=fin_col, lean=0.35, n=10, sig=True),
        dorsal(B, .04, .62, 1.2, 'round', col=fin_col, n=24, sig=True),
        anal(B, .04, .65, 2.8, 'round', col='#7e7468', n=26, sig=True),
        pelvic(B, .74, 5.5, col='#d4c8ba', sig=True),
        pectoral(B, .78, .60, 4.2, col='#a29688', sig=True),
        barbel(B, .92, .88, 3.4, -75, '#b0a496', thick=0.45)
    ]
    F.fins[1]['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 4.6, '#f0ede6')]
    F.mouth = (.36, 1.0)
    return F

# =============================================================================
# 6. GHOST CATSHARK (Apristurus manis) - Swimmer (58x22)
# Specimen: ghostly pale lavender-grey shark; depressed head with long bell-shaped
# paddle snout; D1 is SMALLER than D2; D1 originates over pelvic fins; anal fin is
# short, angular, and opposite D2; heterocercal shark tail with long upper lobe.
# =============================================================================
def ghost_catshark():
    # Asymmetric profile: depressed paddle snout, flat ventral head, rear-shifted fins
    P = [
        (0.00, .10, -.08),
        (0.14, .26, -.20),
        (0.32, .52, -.40),
        (0.54, .82, -.66),
        (0.72, 1.0, -.78),
        (0.86, .80, -.60),
        (0.94, .45, -.30),   # spatulate paddle snout
        (1.00, .12, -.08)
    ]
    back  = ['#383444', '#524c60', '#726a84', '#948ca8', '#b8b0cc', '#dcd4ee']
    flank = ['#443e52', '#605872', '#827a98', '#a69ebd', '#cac2de', '#ece4fe']
    belly = ['#504a60', '#706882', '#948ca8', '#b8b0ce', '#ded6ee', '#f8f2fe']
    
    # Cat eye slit placed on upper flank (t=0.38)
    F = Fish('ghost_catshark', 46, 9.4, P, [(0.40, 0.44, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=8, eye=(0.82, 0.38, 2, '#c8c0d8'))
    B = F.B
    F.marks += [m_bar(B, .82, .6, .35, .45, '#14101a', lean=0.0)]
    F.marks += [m_stripe(B, .84, .98, .32, .6, '#524c60')]
    
    fin_col = '#827a98'
    # D1 is smaller (h=2.2) over pelvic; D2 is larger (h=3.0); Anal fin is angular under D2
    # Caudal has strong upper lobe (upper=1.5, lower=0.6)
    F.fins += [
        caudal(B, 'deepfork', 6.8, col=fin_col, sig=True, upper=1.5, lower=0.6),
        dorsal(B, .40, .50, 2.2, 'tri', col=fin_col, lean=0.45, n=6, sig=True),
        dorsal(B, .20, .32, 3.0, 'tri', col=fin_col, lean=0.45, n=7, sig=True),
        anal(B, .18, .34, 2.6, 'round', col='#a69ebd', n=8, sig=True),
        pelvic(B, .52, 3.2, col='#a69ebd', sig=True),
        pectoral(B, .74, .68, 4.4, col='#cac2de', sig=True)
    ]
    F.mouth = (.35, 1.0)
    return F

# =============================================================================
# 7. POINTY-NOSED BLUE CHIMAERA (Hydrolagus trolli) - Swimmer (54x28)
# Specimen: conical pointed duckbill snout; tall triangular D1 with sharp white spine;
# continuous low D2 fin fold; NO ANAL FIN (genus Hydrolagus); massive triangular wing
# pectorals for underwater flight; whip tail filament; stitched sensory canals.
# =============================================================================
def pointy_nosed_blue_chimaera():
    # Asymmetric profile: conical duckbill snout, dorsal crest at D1, no anal fin
    P = [
        (0.00, .04, -.04),
        (0.14, .16, -.14),
        (0.32, .44, -.36),
        (0.52, .80, -.68),
        (0.70, 1.0, -.82),   # dorsal crest at D1!
        (0.86, .84, -.68),
        (0.95, .42, -.30),   # conical duckbill snout
        (1.00, .08, -.05)
    ]
    back  = ['#1e2232', '#2c344a', '#404c6a', '#5a6a90', '#788ab6', '#9ab0dc']
    flank = ['#262c3e', '#38425e', '#4e5c82', '#6c7ea8', '#8ea2d0', '#b0c6f4']
    belly = ['#30384c', '#445070', '#5e6e96', '#7e90c0', '#a2b4e4', '#c6d8ff']
    
    # Large eye placed high (t=0.38)
    F = Fish('pointy_nosed_blue_chimaera', 46, 11.2, P, [(0.40, 0.44, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.86, 0.38, 3, '#141824'))
    B = F.B
    # Stitched cephalic lateral line canals on head and snout
    F.marks += [m_stripe(B, .16, .84, .42, .6, '#b0c6f4')]
    F.marks += [m_bar(B, .88, .8, .20, .60, '#b0c6f4', lean=-0.3)]
    F.marks += [m_bar(B, .92, .8, .25, .65, '#b0c6f4', lean=0.3)]
    F.marks += [m_bar(B, .85, .8, .40, .80, '#b0c6f4', lean=-0.4)]
    
    fin_col = '#5a6a90'
    # D1 tall with spine; D2 low ribbon; NO ANAL FIN; huge wing pectorals
    F.fins += [
        caudal(B, 'round', 2.2, col=fin_col, sig=True),
        dorsal(B, .68, .80, 6.6, 'spiny', col=fin_col, lean=0.3, n=8, sig=True),
        dorsal(B, .10, .64, 2.0, 'round', col=fin_col, n=20, sig=True),
        pelvic(B, .56, 3.2, col='#7e90c0', sig=True),
        pectoral(B, .74, .64, 6.8, width=0.9, col='#8ea2d0', sig=True)
    ]
    # White venomous spine on D1
    F.fins[1]['band'] = [(lambda X, Y, B=B: Y > B.top(np.clip(X, 0, B.L)) + 4.8, '#f4f8fe')]
    F.mouth = (.38, 1.0)
    return F

# =============================================================================
# 8. BLACK SWALLOWER (Chiasmodon niger) - Swimmer (46x24)
# Specimen: cavernous jaws with needle fangs; ENORMOUS DISTENDED SAGGING BELLY SAC
# hanging well below the body line with semi-translucent coiled prey; dorsal line
# relatively straight; anal fin under D2.
# =============================================================================
def black_swallower():
    # Asymmetric profile: dorsal is shallow (top=0.60), belly sags deeply (bot=-1.0)
    P = [
        (0.00, .12, -.12),
        (0.14, .28, -.24),
        (0.35, .48, -.65),   # stomach starts drooping!
        (0.55, .55, -1.0),   # deep distended sagging belly sac!
        (0.72, .62, -.92),   # anterior belly
        (0.86, .60, -.52),   # throat
        (0.95, .38, -.28),   # cavernous jaw cleft
        (1.00, .10, -.06)
    ]
    back  = ['#101016', '#1a1a24', '#282836', '#3c3c4e', '#54546a', '#707088']
    flank = ['#14141c', '#20202c', '#303040', '#444458', '#5e5e76', '#7c7c96']
    belly = ['#181822', '#262634', '#38384a', '#4e4e64', '#6a6a84', '#8a8aa6']
    
    # Eye on upper snout (t=0.34)
    F = Fish('black_swallower', 38, 13.0, P, [(0.40, 0.44, back), (0.80, 0.80, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.86, 0.34, 2, '#0a0a10'))
    B = F.B
    
    # Huge cavernous open mouth cleft
    F.marks += [m_stripe(B, .82, .99, .42, .8, '#08080c')]
    # Upward & downward needle fangs
    F.marks += [m_bar(B, .94, .7, .28, .44, '#ffffff', lean=-0.3)]
    F.marks += [m_bar(B, .90, .7, .40, .58, '#ffffff', lean=0.3)]
    
    # Semi-translucent dark distended stomach sac with swallowed prey coiled inside!
    F.marks += [m_region(B, .38, .70, .55, 1.0, '#1c1c28')]
    F.marks += [m_spot(B, .54, .82, 1.6, '#38384c')]
    F.marks += [m_spot(B, .48, .78, 1.2, '#484860')]
    
    fin_col = '#303040'
    F.fins += [
        caudal(B, 'fork', 4.5, col=fin_col, sig=True),
        dorsal(B, .56, .68, 2.8, 'spiny', col=fin_col, lean=0.3, n=8, sig=True),
        dorsal(B, .20, .42, 3.2, 'round', col=fin_col, lean=0.4, n=11, sig=True),
        anal(B, .18, .38, 2.6, 'round', col=fin_col, lean=0.4, n=9, sig=True),
        pelvic(B, .74, 2.6, col='#5e5e76', sig=True),
        pectoral(B, .82, .56, 3.8, col='#5e5e76', sig=True)
    ]
    F.mouth = (.42, 1.0)
    return F

# =============================================================================
# 9. STOPLIGHT LOOSEJAW (Malacosteus niger) - Swimmer (58x20)
# Specimen: deep-sea stomiiform dragonfish; iconic FLOORLESS JAW (lower jaw is an open
# curved bar with NO mouth floor membrane connecting to throat, allowing lightning-fast
# kinematic strike without water drag); massive needle fangs on premaxilla and mandible;
# large teardrop glowing CRIMSON-RED SUBORBITAL PHOTOPHORE (red searchlight) and smaller
# glowing emerald-green postorbital photophore; clustered posterior dorsal, anal, and
# forked caudal propulsion unit.
# =============================================================================
def stoplight_loosejaw():
    CW, CH = 60, 20
    black_body = pal.ramp('#1a1a24', step=0.07)
    black_dk   = pal.ramp('#0c0c12', step=0.07)
    black_lt   = pal.ramp('#2c2c3e', step=0.07)
    fin_col    = pal.ramp('#262638', step=0.07)
    
    def frame(f, idle=False):
        ph = PH[f]
        sw = ph * 0.7
        P = []
        
        # 1. Caudal fin (fork at rear, solidly attached to body)
        caud_pts = [(9.0, 11.5 + sw), (2.0, 7.5 + sw * 1.2), (4.5, 11.5 + sw), (2.0, 15.5 + sw * 1.2), (9.0, 12.5 + sw)]
        P.append(part(caud_pts, fin_col, z=1.0, name='caudal', shade='flat', tone=3, outline=False))
        
        # 2. Dorsal and Anal fins (clustered near caudal peduncle, with fine ray hints)
        dors_pts = [(19.0, 10.5), (12.0, 5.8 + sw * 0.4), (8.0, 11.0 + sw)]
        P.append(part(dors_pts, fin_col, z=1.1, name='dorsal', shade='flat', tone=3, outline=False))
        P.append(line([(12.0, 5.8 + sw * 0.4), (14.0, 10.5)], '#42425a', z=1.2, w=0.4))
        
        anal_pts = [(19.0, 13.5), (12.0, 18.2 + sw * 0.4), (8.0, 13.0 + sw)]
        P.append(part(anal_pts, fin_col, z=1.1, name='anal', shade='flat', tone=3, outline=False))
        P.append(line([(12.0, 18.2 + sw * 0.4), (14.0, 13.5)], '#42425a', z=1.2, w=0.4))
        
        # 3. Slender stomiiform body
        body_poly = [
            (38.0, 9.5),   # nape
            (26.0, 10.0),  # mid-dorsal
            (17.0, 10.5),  # dorsal fin base
            (8.0, 11.5 + sw),   # peduncle top
            (8.0, 13.5 + sw),   # peduncle bot
            (17.0, 14.0),  # anal fin base
            (26.0, 14.5),  # mid-ventral
            (37.0, 14.0),  # throat/cleithrum
        ]
        P.append(part(body_poly, black_body, z=2.0, name='body', shade='dome', tone=3, lightp=(0.60, 0.30)))
        
        # 4. Pectoral & Pelvic fins
        P.append(part(cap([(36.0, 13.5), (31.0, 15.5)], [0.8, 0.5]), black_lt, z=3.2, name='pectoral', shade='flat', tone=4, outline=False))
        P.append(part(cap([(24.0, 14.5), (21.5, 17.0)], [0.7, 0.4]), fin_col, z=1.2, name='pelvic', shade='flat', tone=2, outline=False))
        
        # 5. Cranium (Upper head - arched above, empty water below!)
        cranium_poly = [
            (37.0, 13.0),  # jaw hinge joint
            (37.0, 9.0),   # occiput / nape
            (42.0, 7.0),   # crown arch
            (48.0, 7.5),   # forehead
            (53.0, 9.5),   # snout tip
            (52.0, 11.2),  # premaxilla anterior
            (45.0, 11.2),  # upper mouth roof
            (38.0, 12.0)   # palate
        ]
        P.append(part(cranium_poly, black_body, z=2.2, name='cranium', shade='dome', tone=3, lightp=(0.65, 0.25)))
        
        # 6. Upper recurved needle fangs (clean, sharp 1px white lines pointing down)
        P.append(line([(52.0, 11.2), (51.0, 13.6)], '#ffffff', z=3.5, w=0.35))
        P.append(line([(48.0, 11.2), (47.0, 13.8)], '#ffffff', z=3.5, w=0.35))
        P.append(line([(44.0, 11.4), (43.0, 13.4)], '#ffffff', z=3.5, w=0.35))
        
        # 7. The "Loose" Lower Jaw (Mandible)
        # Curves down and scoops forward past the snout to (55.0, 12.5)!
        mandible_pts = [(37.0, 13.0), (43.5, 16.0), (50.0, 15.5), (55.0, 12.5)]
        P.append(part(cap(mandible_pts, [1.0, 0.9, 0.8, 0.7]), black_lt, z=2.5, name='mandible', shade='flat', tone=4, outline=False, sep=False))
        
        # 8. Lower recurved needle fangs (clean, sharp 1px white lines pointing up into mouth cavity!)
        P.append(line([(54.5, 12.5), (52.5, 9.5)], '#ffffff', z=3.5, w=0.35))
        P.append(line([(49.5, 15.2), (48.0, 12.0)], '#ffffff', z=3.5, w=0.35))
        P.append(line([(44.5, 15.8), (43.5, 13.2)], '#ffffff', z=3.5, w=0.35))
        
        # 9. Elastic hyoid ligament cord
        P.append(line([(44.5, 15.6), (38.0, 13.8)], '#545468', z=2.3, w=0.4))
        
        # 10. PHOTOPHORES:
        # A) Large teardrop ruby-red suborbital searchlight
        P.append(part(ell(45.0, 9.8, 1.4, 0.9, -15), ['#ff1818'] * 6, z=4.0, name='red_light', shade='flat', tone=5, outline=False, sep=False))
        P.append(part(ell(45.0, 9.8, 0.7, 0.4, -15), ['#ffa8a8'] * 6, z=4.1, name='red_core', shade='flat', tone=5, outline=False, sep=False))
        
        # B) Small glowing emerald postorbital spot
        P.append(part(ell(41.2, 8.0, 0.6, 0.6, 0), ['#20f090'] * 6, z=4.0, name='green_light', shade='flat', tone=5, outline=False, sep=False))
        
        # 11. Eye: dark with specular glint
        eyes = [(44.0, 8.0, '#ffffff'), (44.5, 8.0, '#08080c')]
        
        return P, eyes
        
    return PartSwimmer('stoplight_loosejaw', frame, CW, CH, tilt=6)

# =============================================================================
# 10. BLOB SCULPIN (Psychrolutes phrictus) - Benthic Crawler (48x20)
# Specimen: massive rounded bread-loaf domed forehead; grumpy downturned mouth with
# prominent pale lower lip; bulbous potato nose; giant fan pectoral fins resting
# flat on seafloor line (y=CH-1); mottled gelatinous cel-shading; 100% static head and body.
# =============================================================================
def blob_sculpin():
    CW, CH = 48, 22
    sculpin_ramp = pal.ramp('#8e787c', step=0.07)
    sculpin_dk   = pal.ramp('#584448', step=0.07)
    sculpin_lt   = pal.ramp('#ba9ea4', step=0.07)
    lip_col      = ['#d8c0c4', '#ebd8dc', '#f8ecee', '#ebd8dc', '#d8c0c4', '#c0a8ac']
    
    def frame(f, idle):
        P = []
        sw = 0.0 if idle else PH[f] * 0.6
        
        # 1. Main body: huge rounded bread-loaf dome on top, flat ventral belly on floor
        body_poly = [
            (44.0, 13.0),  # snout apex (potato nose)
            (41.0, 6.0),   # forehead dome
            (34.0, 2.8),   # cranial crest apex
            (24.0, 4.0),   # dorsal slope
            (16.0, 7.5),   # dorsal taper
            (8.0, 11.0),   # caudal peduncle top
            (3.0, 11.5 + sw * 0.4),   # tail tip top
            (3.0, 17.5 + sw * 0.4),  # tail tip bot
            (8.0, 18.0),   # caudal peduncle bot
            (16.0, 20.5),  # ventral belly resting on floor (y=CH-1)!
            (32.0, 20.5),  # ventral belly resting on floor (y=CH-1)!
            (40.0, 19.5),  # lower jaw base
            (45.0, 16.5),  # fleshy lower lip
        ]
        P.append(part(body_poly, sculpin_ramp, z=2.0, name='body', shade='dome', tone=3, lightp=(0.65, 0.28)))
        
        # 2. Forehead dome & potato nose highlight (blended smoothly into body volume!)
        P.append(part(ell(35.0, 7.5, 8.5, 4.5, -8), sculpin_lt, z=2.2, name='head_dome', shade='dome', tone=4, outline=False, sep=False))
        P.append(part(ell(42.5, 12.0, 3.2, 2.5, -5), sculpin_lt, z=2.4, name='snout_bulb', shade='dome', tone=4, outline=False, sep=False))
        
        # 3. FROWNING downturned mouth with thick pale lower lip!
        P.append(part(cap([(42.5, 14.0), (37.0, 16.5)], [0.9, 0.6]), sculpin_dk, z=2.5, name='frown_crease', shade='flat', tone=1, outline=False, sep=False))
        P.append(part(ell(41.5, 16.8, 2.8, 1.4, 15), lip_col, z=2.6, name='lower_lip', shade='flat', tone=5, outline=False, sep=False))
        
        # 4. Pectoral fin: large fan resting flat on seafloor (y=CH-1)!
        pec_poly = [
            (34.0, 12.5),
            (24.0 - sw * 0.4, 15.0),
            (26.0 - sw * 0.7, 20.5),  # resting on floor line!
            (36.0 + sw * 0.4, 20.5),  # resting on floor line!
            (38.0, 16.0)
        ]
        P.append(part(pec_poly, sculpin_dk, z=3.0, name='pec_fan', shade='flat', tone=2, outline=False, sep=False))
        for rx in [28.0, 31.0, 34.0]:
            P.append(line([(rx, 20.5), (rx + 2.0, 15.0)], '#bca2a8', z=3.2, w=0.4))
        
        # 5. Soft rounded caudal fin
        tail_poly = [(8.0, 11.0), (2.0, 9.5 + sw * 0.5), (0.5, 14.5 + sw * 0.7), (2.0, 19.5 + sw * 0.5), (8.0, 17.5)]
        P.append(part(tail_poly, sculpin_dk, z=1.5, name='caudal', shade='flat', tone=2, outline=False))
        
        # 6. Mottled skin spots & dermal papillae (sep=False)
        for sx, sy, r in [(30.0, 6.0, 1.2), (22.0, 8.5, 1.1), (17.0, 12.5, 1.0), (35.0, 11.5, 1.2), (28.0, 13.5, 1.1), (39.0, 8.5, 0.9)]:
            P.append(part(ell(sx, sy, r, r * 0.8, 0), sculpin_dk, z=2.3, name=f'spot_{sx}_{sy}', shade='flat', tone=1, outline=False, sep=False))
            
        # 7. Eye: placed on top-front of head with grumpy glare
        eyes = [(38.5, 7.5, '#ffffff'), (39.0, 7.5, '#181214')]
        
        return P, eyes
        
    return Crawler('blob_sculpin', frame, CW, CH, prefix='crawl_')

# =============================================================================
# 11. PINK SEA TOAD (Chaunacops coloratus) - Benthic Crawler (32x20)
# Specimen: plump cubical water-balloon body (smooth continuous dome, no hard circular
# cutout); glowing bioluminescent esca lure in frontal depression; grumpy upturned
# angler pout; arm-like elbowed walking pectoral and pelvic feet resting firmly on
# floor line (y=CH-1); 100% static head and body across frames.
# =============================================================================
def pink_sea_toad():
    CW, CH = 34, 22
    # Authentic soft dusty rose / pastel peach-pink palette matching NOAA/MBARI live in-situ specimens
    toad_rp = pal.ramp('#df9aa8', step=0.07)
    toad_dk = pal.ramp('#8e5060', step=0.07)
    toad_lt = pal.ramp('#f6d4dc', step=0.07)
    lip_col = ['#f4bcc8', '#f8d2dc', '#fce8ee', '#f8d2dc', '#f4bcc8', '#d89aa8']
    lure_col= ['#fff8d0', '#ffffff', '#ffffff', '#fff8d0', '#ffe8a0', '#ffd070']
    
    def frame(f, idle):
        P = []
        sw = 0.0 if idle else PH[f] * 0.6
        
        # 1. Globular, plump, rounded flabby body (soft curves, true deep-sea toad morphology)
        body_poly = [
            (29.0, 11.5),  # blunt rounded snout apex
            (27.5, 7.0),   # rounded forehead
            (23.0, 4.0),   # high cranial dome
            (16.0, 4.2),   # dorsal arch
            (10.0, 6.5),   # sloping back
            (5.0, 10.5),   # caudal peduncle top
            (2.5, 12.0 + sw * 0.3), # tail base
            (5.0, 14.5),   # caudal peduncle bottom
            (9.0, 17.5),   # posterior belly
            (16.0, 20.0),  # sagging fat belly resting flat
            (24.0, 20.0),  # anterior belly resting flat
            (28.5, 16.5),  # fleshy rounded chin
            (29.5, 14.0)   # lower lip
        ]
        P.append(part(body_poly, toad_rp, z=2.0, name='body', shade='dome', tone=3, lightp=(0.60, 0.25)))
        
        # Soft dorsal cranial highlight dome
        P.append(part(ell(20.0, 7.5, 6.5, 2.8, -5), toad_lt, z=2.2, name='cranial_hi', shade='dome', tone=4, outline=False, sep=False))
        # Soft belly volume shading
        P.append(part(ell(19.0, 16.5, 7.0, 2.5, 0), toad_dk, z=2.1, name='belly_shadow', shade='dome', tone=2, outline=False, sep=False))
        
        # 2. Esca lure: illicial cavity + glowing lure bulb on forehead
        P.append(part(ell(25.5, 6.5, 1.3, 1.0, -10), toad_dk, z=2.4, name='esca_pit', shade='flat', tone=1, outline=False, sep=False))
        P.append(part(ell(25.5, 5.8, 1.0, 1.0, 0), lure_col, z=3.5, name='lure', shade='flat', tone=5, outline=False, sep=False))
        
        # 3. Cavernous wide mouth: natural fleshy lips (NO harsh black pencil line!)
        # Soft oral groove (tone 2 of body, subtle and organic)
        P.append(part(cap([(28.5, 13.0), (24.0, 15.0)], [0.7, 0.4]), toad_dk, z=2.4, name='mouth_crease', shade='flat', tone=2, outline=False, sep=False))
        # Fleshy upper lip pad
        P.append(part(ell(28.8, 12.5, 1.4, 0.9, -15), lip_col, z=2.5, name='upper_lip', shade='flat', tone=4, outline=False, sep=False))
        # Fleshy lower lip / chin pad
        P.append(part(ell(28.2, 15.0, 1.6, 1.0, -25), lip_col, z=2.5, name='lower_lip', shade='flat', tone=3, outline=False, sep=False))
        
        # 4. Small fan-shaped caudal fin
        tail_poly = [(4.5, 11.5), (1.0, 9.5 + sw * 0.4), (1.0, 14.5 + sw * 0.4), (4.5, 13.5)]
        P.append(part(tail_poly, toad_dk, z=1.5, name='caudal', shade='flat', tone=2, outline=False))
        
        # 5. MUSCULAR ELBOWED WALKING LIMB (pectoral fin) resting on floor (y=21.0)
        p_shoulder = (21.0, 13.5)
        p_elbow    = (17.5 - sw * 0.4, 17.5)
        p_wrist    = (21.5 + sw * 0.7, 21.0)
        P.append(part(cap([p_shoulder, p_elbow, p_wrist], [1.6, 1.3, 1.5]), toad_lt, z=3.0, name='pec_arm', shade='dome', tone=4, outline=False, sep=False))
        # Splayed ray fingers / foot pad on seafloor
        P.append(part(ell(21.5 + sw * 0.7, 21.0, 2.0, 1.0, 0), lip_col, z=3.1, name='pec_foot', shade='flat', tone=5, outline=False, sep=False))
        
        # Pelvic walking foot under belly
        pel_arm = [(14.5, 16.5), (13.5 + sw * 0.4, 21.0)]
        P.append(part(cap(pel_arm, [1.2, 1.2]), toad_dk, z=0.5, name='pelvic', shade='flat', tone=2, outline=False))
        
        # 6. Eye: dark pupil with subtle whitish corneal ring
        eyes = [(26.0, 9.0, '#ffffff'), (26.4, 9.0, '#241018')]
        
        return P, eyes
        
    return Crawler('pink_sea_toad', frame, CW, CH, prefix='crawl_')

# =============================================================================
# 12. THORNY SKATE (Amblyraja radiata) - Benthic Floor Crawler / Glider (52x14)
# Specimen: benthic skate resting flat on seafloor mud:
# - Ventral base is 100% FLAT ON THE SEAFLOOR (y=CH-1)!
# - Dorsal disc slopes up to raised cranial vault and spiracle!
# - Solid continuous slender dark brown tail with 2 tiny dorsals near tip!
# - BOLD WHITE STAR-THORNS standing sharply ON TOP of the dorsal midline and tail!
# - Strictly NO vertical mirror or vertical symmetry!
# =============================================================================
def thorny_skate():
    CW, CH = 56, 18
    skate_body = pal.ramp('#5c4a38', step=0.08)
    skate_dk   = pal.ramp('#382a1c', step=0.08)
    skate_lt   = pal.ramp('#8e745a', step=0.08)
    thorn_col  = ['#f4f0e8', '#ffffff', '#ffffff', '#f4f0e8', '#e8e0d4', '#d8cebe']
    
    def frame(f, idle):
        P = []
        sw = 0.0 if idle else PH[f] * 0.5
        
        # 1. Far lateral wing apex (in background)
        far_wing = [(22.0, 9.5), (32.0, 6.0), (43.0, 11.5), (37.0, 15.0)]
        P.append(part(far_wing, skate_dk, z=0.8, name='far_wing', shade='flat', tone=2, outline=False))
        
        # 2. Main diamond disc mass:
        # Ventral bottom is 100% FLAT ON FLOOR (y=16.5 to 17.0), dorsal surface arches up!
        disc_poly = [
            (50.0, 14.5),  # pointed rostrum tip
            (44.0, 9.5),   # anterior snout ridge
            (33.0, 6.5),   # outer wing apex / dorsal ridge
            (20.0, 10.0),  # posterior wing margin
            (14.0, 13.0),  # base of tail
            (18.0, 16.8),  # pelvic lobe resting on floor (y=CH-1)!
            (38.0, 16.8),  # ventral rim resting on floor (y=CH-1)!
            (49.0, 16.0)   # lower snout
        ]
        P.append(part(disc_poly, skate_body, z=2.0, name='disc', shade='dome', tone=3, lightp=(0.60, 0.25)))
        
        # 3. Raised dorsal head vault & eye ridge on top (smooth blend, sep=False)
        P.append(part(ell(39.0, 8.0, 5.2, 2.8, -15), skate_lt, z=2.4, name='cranium', shade='dome', tone=4, outline=False, sep=False))
        # Raised spiracle behind eye
        P.append(part(ell(35.5, 7.2, 1.5, 1.0, 15), skate_dk, z=2.5, name='spiracle', shade='flat', tone=1, outline=False, sep=False))
        
        # 4. Slender continuous tail (solid dark brown tube)
        tail_pts = [(15.0, 13.5), (9.0, 13.0), (4.0, 12.5 + sw * 0.4), (1.0, 12.0 + sw * 0.8)]
        P.append(part(cap(tail_pts, [1.5, 1.2, 1.0, 0.8]), skate_dk, z=1.8, name='tail', shade='flat', tone=2, outline=False))
        
        # Two tiny dorsal fins near tail tip (standing on top of the tail!)
        P.append(part(ell(5.5, 10.8 + sw * 0.5, 1.4, 1.0, -20), skate_lt, z=2.2, name='dorsal1', shade='flat', tone=4, outline=False))
        P.append(part(ell(2.2, 10.2 + sw * 0.7, 1.1, 0.8, -20), skate_lt, z=2.2, name='dorsal2', shade='flat', tone=4, outline=False))
        
        # 5. BOLD WHITE STAR-THORNS ON TOP OF DORSAL RIDGE AND TAIL!
        # Head & snout thorns
        P.append(part(ell(45.0, 11.2, 0.7, 0.7, 0), thorn_col, z=3.5, name='t_rostrum', shade='flat', tone=5, outline=False, sep=False))
        P.append(part(ell(42.0, 8.8, 0.8, 0.8, 0), thorn_col, z=3.5, name='t_snout', shade='flat', tone=5, outline=False, sep=False))
        P.append(part(ell(38.0, 6.6, 0.8, 0.8, 0), thorn_col, z=3.5, name='t_eye', shade='flat', tone=5, outline=False, sep=False))
        P.append(part(ell(34.0, 6.8, 0.8, 0.8, 0), thorn_col, z=3.5, name='t_scapular', shade='flat', tone=5, outline=False, sep=False))
        
        # Midline spine thorns (sitting right along the top contour of the back!)
        for i, (tx, ty) in enumerate([(29.0, 7.5), (24.0, 8.8), (19.0, 10.2), (14.5, 11.8)]):
            P.append(part(ell(tx, ty, 0.9, 0.9, 0), thorn_col, z=3.5, name=f'thorn_{i}', shade='flat', tone=5, outline=False, sep=False))
        
        # Tail thorns (sitting ON TOP of the tail, y=11.5 while tail is at y=13.0!)
        P.append(part(ell(10.0, 11.5 + sw * 0.3, 0.8, 0.8, 0), thorn_col, z=3.5, name='t_tail_1', shade='flat', tone=5, outline=False, sep=False))
        P.append(part(ell(7.5, 11.2 + sw * 0.4, 0.7, 0.7, 0), thorn_col, z=3.5, name='t_tail_2', shade='flat', tone=5, outline=False, sep=False))
            
        # 6. Pale white leading edge along snout
        edge_pts = [(50.0, 14.5), (44.0, 9.5), (33.0, 6.5)]
        P.append(line(edge_pts, '#ded6c6', z=2.9, w=0.4))
        
        # 7. Eye: raised on top of cranium, white reflective iris with dark pupil
        eyes = [(39.5, 7.5, '#ffffff'), (39.5, 8.0, '#141008')]
        
        return P, eyes
        
    return Crawler('thorny_skate', frame, CW, CH, prefix='crawl_')

# =============================================================================
# GODOT SCENE PARAMETERS (Tank viewport 640x360)
# =============================================================================
SCENE = {
    'sablefish': dict(band=(140, 310), speed=24, fps=10, crowd=50),
    'northern_cutthroat_eel': dict(band=(180, 325), speed=18, fps=9, crowd=45),
    'giant_cusk_eel': dict(band=(180, 330), speed=14, fps=8, crowd=55, rest=(1.0, 3.0)),
    'blacktail_snailfish': dict(band=(190, 335), speed=12, fps=8, crowd=40, rest=(1.5, 4.0)),
    'giant_grenadier': dict(band=(150, 320), speed=16, fps=8, crowd=60),
    'ghost_catshark': dict(band=(140, 310), speed=20, fps=9, crowd=50),
    'pointy_nosed_blue_chimaera': dict(band=(120, 290), speed=22, fps=8, crowd=55),
    'black_swallower': dict(band=(80, 240), speed=16, fps=8, crowd=40, rest=(1.0, 3.5)),
    'stoplight_loosejaw': dict(band=(90, 260), speed=18, fps=8, crowd=40, rest=(1.5, 4.0)),
    'blob_sculpin': dict(speed=4, fps=6, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 5), idle_time=(3, 7), crowd_radius=(50, 8)),
    'pink_sea_toad': dict(speed=3, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 6), idle_time=(3, 8), crowd_radius=(35, 8)),
    'thorny_skate': dict(speed=6, fps=6, move_prefix='crawl_', bob_amount=0.0, move_time=(3, 7), idle_time=(2, 5), crowd_radius=(60, 8)),
}

