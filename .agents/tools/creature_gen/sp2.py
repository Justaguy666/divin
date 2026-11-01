"""Clear Spring batch 2 - medium swimmers, each defined from its species name.
Redesigned with unique silhouettes, dedicated palettes and clean cel-shading.
"""
import numpy as np
from swim import Fish, dorsal, anal, adipose, caudal, pectoral, pelvic, barbel, m_stripe, m_bar, m_spot, m_region, m_poly, m_dash
from pal import ramp, FAM, fc
from v3h import m_hline, scatter, fin_spots, trail
from sp1 import bands, np_r

ALL = ['pearl_cichlid', 'chanchito', 'pike_cichlid', 'lake_chubsucker', 'redbreast_sunfish',
       'spotted_sunfish', 'suwannee_bass', 'three_spot_piau', 'striped_mullet', 'banded_knifefish']

def pearl_cichlid():
    # 1. Pearl Cichlid: Geophagus brasiliensis - deep oval body, sloping forehead, rich crimson/wine-red fins, glowing turquoise-cyan pearl spangles, bold dark flank blotch
    P = [
        (0.00, .32, -.30),
        (0.12, .54, -.48),
        (0.28, .90, -.86),
        (0.48, 1.0, -.98),
        (0.66, 1.0, -.96),
        (0.80, .86, -.78),
        (0.90, .64, -.54),
        (0.96, .38, -.28),
        (1.00, .10, -.10)
    ]
    back  = ['#1c2822', '#2c4036', '#426052', '#5e8674', '#84b29c', '#b4ded0']
    flank = ['#222a24', '#38463c', '#54685a', '#769280', '#9ebcb0', '#d0e8e0']
    belly = ['#262420', '#403a34', '#605850', '#887c72', '#b6a89c', '#e4d8cc']
    F = Fish('pearl_cichlid', 28, 14.8, P, [(0.34, 0.38, back), (0.82, 0.86, flank), (1.01, 1.01, belly)], tilt=16, eye=(0.81, 0.38, 2, '#d44a2c'))
    B = F.B
    # Bold black mid-flank blotch
    F.marks += [m_spot(B, .44, .48, 2.0, '#141814')]
    # Dark vertical bars (subtle)
    for u in (.22, .34, .56, .68):
        F.marks += [m_bar(B, u, 1.2, .06, .84, '#24342a')]
    # Glittering turquoise-cyan pearl spangles
    rng = np.random.RandomState(42)
    for u, t in zip(rng.uniform(.18, .76, 28), rng.uniform(.18, .80, 28)):
        F.marks += [m_spot(B, u, t, 0.55, '#76f0e4')]
    for u, t in zip(rng.uniform(.72, .92, 10), rng.uniform(.30, .68, 10)):
        F.marks += [m_spot(B, u, t, 0.45, '#5ce0d4')]
    # Rich wine-red / crimson fins with bright turquoise rim/spangles
    d = dorsal(B, .20, .78, 5.8, shape='spiny', col='#b82818', lean=0.6, alpha=(240, 175), rim='#78e8dc', n=14)
    c = caudal(B, shape='round', ln=7.6, spread=12.4, col='#be2c1c', rim='#80ecde')
    a = anal(B, .18, .46, 4.4, shape='tri', col='#b42416', lean=0.5, rim='#78e8dc', n=9)
    pel = pelvic(B, .56, 4.0, col='#d03824')
    pec = pectoral(B, .78, .60, 3.6, col='#84b8a8')
    F.fins += [c, d, a, pel, pec]
    F.gill = (.74, .28, .85, 1.2)
    F.mouth = (.46, 0.8)
    return F

def chanchito():
    # 2. Chanchito: chunky oval chameleon cichlid, steep sloping forehead, sand-bronze body, bold mid-body blotch, turquoise cheek spots
    P = [(0, .36, -.36), (.12, .54, -.50), (.28, .84, -.80), (.46, 1.0, -.94), (.62, .98, -.96), (.76, .86, -.84), (.88, .64, -.58), (.95, .32, -.30), (1, .06, -.10)]
    back  = ['#3a2412', '#5e3c20', '#885a34', '#b68052', '#dcb084', '#f6dfcc']
    flank = ['#402a16', '#664426', '#94663e', '#c48e5e', '#e4bfa0', '#f8ece2']
    belly = ['#483422', '#72543a', '#a27e5c', '#d0aa84', '#eed2b8', '#faf2ea']
    F = Fish('chanchito', 30, 17.5, P, [(0.36, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=15, eye=(0.80, 0.36, 2, '#d44020'))
    B = F.B
    F.marks += [m_bar(B, u, 2.2, .06, .86, '#241408') for u in (.18, .34, .64, .78)]
    F.marks += [m_spot(B, .48, .50, 2.5, '#120a04')]
    F.marks += [m_spot(B, u, t, 0.9, '#4ee0d0') for u, t in ((.84, .52), (.90, .64), (.82, .68))]
    dfin = dorsal(B, .06, .78, 5.6, 'long', col='#c48e5e', lean=-0.5, n=16, amp=0.6)
    afin = anal(B, .06, .42, 5.2, 'long', col='#c48e5e', lean=-0.5, n=12, amp=0.6)
    dfin['band'] = [fin_spots([(2.0, B.top(2.0) + 3.2), (4.6, B.top(4.6) + 3.6)], 0.75, '#28180a')]
    afin['band'] = [fin_spots([(2.4, B.bot(2.4) - 3.0)], 0.75, '#28180a')]
    F.fins += [caudal(B, 'round', 7.4, col='#c48e5e'), dfin, afin,
               pelvic(B, .60, 5.0, ang=-68, col='#dcb084'), pectoral(B, .72, .60, 4.0, col='#e4bfa0')]
    return F

def pike_cichlid():
    # 3. Pike Cichlid: elongated pike-shaped torpedo predator, projecting lower jaw, stripe from snout through eye, gold-ringed ocellus
    P = [(0, .32, -.32), (.10, .46, -.44), (.30, .80, -.78), (.50, .96, -.92), (.70, 1.0, -.94), (.84, .86, -.80), (.93, .54, -.50), (.98, .26, -.28), (1, .14, -.22)]
    back  = ['#24322a', '#3a5044', '#567464', '#7a9c8a', '#b0ccbe', '#e4f0ea']
    flank = ['#283830', '#425a4e', '#648474', '#8eb09e', '#c4dcd0', '#eef6f2']
    belly = ['#32423a', '#4e6458', '#748e80', '#a0bea8', '#d2e6da', '#f4f8f6']
    F = Fish('pike_cichlid', 38, 10.6, P, [(0.36, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.85, 0.38, 2, '#c83420'))
    B = F.B
    F.marks += [m_stripe(B, .08, 1.0, [(.08, .52), (.50, .50), (1.0, .46)], 1.8, '#141c18'),
                m_spot(B, .70, .44, 2.3, '#f4b828'),
                m_spot(B, .70, .44, 1.3, '#101412'),
                m_spot(B, .05, .40, 1.4, '#101412')]
    F.fins += [caudal(B, 'round', 7.0, col='#8eb09e'),
               dorsal(B, .10, .82, 3.4, 'low', col='#7a9c8a', lean=0.2, n=20, amp=0.5),
               anal(B, .08, .30, 3.4, 'round', col='#8eb09e', n=8),
               pelvic(B, .66, 3.4, col='#c4dcd0'), pectoral(B, .76, .58, 4.0, col='#c4dcd0')]
    return F

def lake_chubsucker():
    # 4. Lake Chubsucker: stout oval sucker, arched back, inferior mouth, broad dark lateral band, amber/tangerine lower fins
    P = [(0, .34, -.34), (.10, .48, -.46), (.28, .86, -.80), (.46, 1.0, -.92), (.64, .98, -.92), (.80, .84, -.78), (.90, .58, -.50), (.96, .30, -.26), (1, .08, -.14)]
    back  = ['#342e18', '#544826', '#7e6e3c', '#ac9a5c', '#d6c68a', '#f2e8ce']
    flank = ['#3e361c', '#60542c', '#8e7e44', '#bea864', '#ded09c', '#f6f0d8']
    belly = ['#463e24', '#6c6036', '#9a8c54', '#caa876', '#e4daa8', '#f8f4e2']
    F = Fish('lake_chubsucker', 30, 13.6, P, [(0.38, 0.42, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=14, eye=(0.83, 0.38, 2, '#d4b040'))
    B = F.B
    F.marks += [m_stripe(B, .04, .90, [(0, .52), (.48, .54), (.90, .50)], 1.8, '#1e1a10')]
    F.marks += [m_bar(B, u, 2.0, .0, .32, '#282414') for u in (.35, .55, .72)]
    F.fins += [caudal(B, 'emarg', 7.6, col='#bea864'),
               dorsal(B, .42, .64, 7.0, 'round', col='#ac9a5c', lean=0.3, n=10),
               anal(B, .16, .32, 4.0, 'round', col='#e87834', sig=True),
               pelvic(B, .52, 3.8, col='#f08844', sig=True),
               pectoral(B, .76, .66, 3.8, col='#e4daa8')]
    return F

def redbreast_sunfish():
    # 5. Redbreast Sunfish: deep round disc, fire-orange breast, long narrow black ear flap trailing back, turquoise cheek streaks
    P = [(0, .36, -.36), (.12, .54, -.52), (.28, .86, -.84), (.46, 1.0, -.98), (.62, 1.0, -.96), (.78, .90, -.86), (.88, .68, -.62), (.96, .38, -.34), (1, .06, -.10)]
    back  = ['#142c36', '#264a5a', '#427086', '#6aa0bc', '#a4d0e8', '#def0fa']
    flank = ['#1a3440', '#30586c', '#4e829c', '#78b4d2', '#b2e0f4', '#e6f6fc']
    belly = ['#223e4a', '#3c6478', '#5e90aa', '#8ac4e0', '#c2e6f6', '#ecf8fd']
    F = Fish('redbreast_sunfish', 30, 17.0, P, [(0.36, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=15, eye=(0.81, 0.36, 2, '#c4281c'))
    B = F.B
    orange_ramp = ['#481604', '#7c2808', '#b23e10', '#e45c18', '#ffa066', '#ffdfcc']
    F.patches.append((lambda X, Y, U, T: (T > .55) & (U > .20) & (U < .90), orange_ramp))
    F.marks += [m_stripe(B, .60, .80, [(.60, .38), (.80, .34)], 2.2, '#0c1014')]
    F.marks += [m_stripe(B, .82, .96, [(.82, .56), (.96, .50)], 1.1, '#4ee0f0'),
                m_stripe(B, .80, .92, [(.80, .68), (.92, .64)], 1.1, '#4ee0f0')]
    F.marks += [m_spot(B, u, t, 1.1, '#e45c18') for u, t in ((.30, .32), (.46, .28), (.38, .46), (.24, .44))]
    F.fins += [caudal(B, 'emarg', 7.4, col='#6aa0bc'),
               dorsal(B, .44, .72, 4.6, 'spiny', col='#427086', lean=0.3, n=10),
               dorsal(B, .14, .46, 6.2, 'round', col='#6aa0bc', lean=0.4, n=10),
               anal(B, .12, .40, 5.2, 'round', col='#e45c18', sig=True),
               pelvic(B, .62, 4.4, col='#e45c18', sig=True),
               pectoral(B, .72, .58, 5.2, col='#b2e0f4')]
    return F

def spotted_sunfish():
    # 6. Spotted Sunfish: the dark sunfish, slate-olive disc peppered with black specks, pale-rimmed black ear flap, ruby eye
    P = [(0, .36, -.36), (.12, .52, -.50), (.28, .86, -.84), (.46, 1.0, -.98), (.62, .98, -.96), (.78, .88, -.84), (.88, .66, -.60), (.96, .36, -.32), (1, .08, -.10)]
    back  = ['#1c2428', '#303c42', '#4c5c64', '#70848e', '#a4bac4', '#d8e6ec']
    flank = ['#222c30', '#38464c', '#566a74', '#7c94a0', '#b0c8d4', '#e2eef4']
    belly = ['#2a343a', '#42525a', '#647884', '#8ea6b4', '#c0d6e2', '#ecf4f8']
    F = Fish('spotted_sunfish', 28, 16.0, P, [(0.38, 0.42, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=15, eye=(0.81, 0.36, 2, '#d42018'))
    B = F.B
    F.marks += [m_spot(B, u, t, 0.85, '#0e1214') for u, t in scatter(20, .14, .72, .18, .76, seed=0.24, gap=0.06)]
    F.marks += [m_spot(B, .74, .36, 1.8, '#e6f4f8'),
                m_spot(B, .75, .36, 1.2, '#0c1012')]
    F.fins += [caudal(B, 'round', 7.0, col='#566a74'),
               dorsal(B, .16, .72, 5.2, 'round', col='#566a74', lean=0.2, n=16),
               anal(B, .12, .40, 4.6, 'round', col='#566a74'),
               pelvic(B, .62, 3.8, col='#8ea6b4'),
               pectoral(B, .72, .58, 4.6, col='#b0c8d4')]
    return F

def suwannee_bass():
    # 7. Suwannee Bass: chunky bronze bass, brilliant turquoise/cyan chin & breast, diamond lateral blotches, predatory jaw
    P = [(0, .36, -.36), (.10, .48, -.46), (.28, .82, -.80), (.48, .98, -.96), (.64, 1.0, -.98), (.78, .92, -.92), (.88, .70, -.74), (.96, .38, -.48), (1, .14, -.30)]
    back  = ['#2c2816', '#4a4226', '#72643a', '#a08e54', '#cebe84', '#f0e8ca']
    flank = ['#34301c', '#564e2e', '#807244', '#b0a062', '#d6caa0', '#f4eed6']
    belly = ['#3e3824', '#625a38', '#8e8254', '#beaa76', '#ded4b2', '#f6f2e2']
    F = Fish('suwannee_bass', 34, 13.4, P, [(0.36, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=12, eye=(0.84, 0.36, 2, '#c83420'))
    B = F.B
    cyan_ramp = ['#103848', '#1a5870', '#2884a6', '#3eb2d8', '#7ce0f8', '#d0f6fe']
    F.patches.append((lambda X, Y, U, T: (T > .58) & (U > .70), cyan_ramp))
    F.marks += [m_spot(B, u, .50, 1.8, '#1a140a', aspect=1.4) for u in (.16, .32, .48, .64)]
    F.marks += [m_stripe(B, .82, .94, [(.82, .44), (.94, .40)], 1.1, '#2c2214')]
    F.fins += [caudal(B, 'emarg', 8.4, col='#a08e54'),
               dorsal(B, .44, .68, 4.8, 'spiny', col='#72643a', lean=0.2, n=10),
               dorsal(B, .20, .44, 5.2, 'round', col='#a08e54', lean=0.3, n=10),
               anal(B, .14, .32, 4.4, 'round', col='#a08e54'),
               pelvic(B, .60, 4.0, col='#beaa76'),
               pectoral(B, .76, .58, 4.6, col='#d6caa0')]
    return F

def three_spot_piau():
    # 8. Three-spot Piau: cylindrical streamlined piau, slate-aqua back, 3 bold round black spots, warm honey-amber fins
    P = [(0, .36, -.36), (.10, .48, -.46), (.28, .82, -.80), (.48, 1.0, -.96), (.66, .98, -.96), (.80, .84, -.80), (.90, .58, -.54), (.97, .30, -.30), (1, .10, -.12)]
    back  = ['#1a3034', '#2e5054', '#4a787c', '#74a8ac', '#b0d8dc', '#e2f2f4']
    flank = ['#1e383c', '#345c60', '#548c90', '#80c0c4', '#bee4e8', '#eaf8fa']
    belly = ['#264246', '#406a6e', '#649ea2', '#94d0d4', '#cceef0', '#f2fafc']
    F = Fish('three_spot_piau', 36, 11.4, P, [(0.34, 0.38, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.84, 0.38, 2, '#d8bc50'))
    B = F.B
    F.marks += [m_spot(B, u, .48, 2.1, '#101416') for u in (.08, .38, .64)]
    F.marks += [m_bar(B, u, 2.0, .0, .32, '#182428') for u in (.22, .50, .76)]
    amb = '#e48c3a'
    F.fins += [caudal(B, 'fork', 8.4, col=amb, sig=True),
               dorsal(B, .48, .64, 5.4, 'tri', col='#80c0c4', lean=0.4),
               adipose(B, .16, 2.4, 1.8, col='#4a787c'),
               anal(B, .14, .28, 3.8, 'tri', col=amb, sig=True),
               pelvic(B, .52, 3.8, col='#ec9a48', sig=True),
               pectoral(B, .78, .66, 3.8, col='#bee4e8')]
    return F

def striped_mullet():
    # 9. Striped Mullet: robust silvery torpedo, flattened head, two widely spaced dorsals, thin dark scale stripes, pectoral spot
    P = [(0, .36, -.36), (.10, .46, -.46), (.28, .80, -.82), (.48, .96, -.98), (.66, 1.0, -.98), (.82, .92, -.86), (.92, .70, -.60), (.98, .42, -.30), (1, .16, -.08)]
    back  = ['#22303e', '#384c60', '#56728c', '#7e9cb6', '#bad0e2', '#e6f0f8']
    flank = ['#283848', '#40566c', '#62809a', '#8eb0cc', '#cadcf0', '#f0f6fc']
    belly = ['#324456', '#4e6880', '#7492ae', '#a4c2dc', '#d8e8f6', '#f6faff']
    F = Fish('striped_mullet', 36, 11.2, P, [(0.36, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=10, eye=(0.86, 0.40, 2, '#d0d8c0'))
    B = F.B
    F.marks += [m_hline(B, .06, .82, y, 1.0, '#1c2834') for y in (2.4, 0.8, -0.8)]
    F.marks += [m_spot(B, .74, .32, 1.4, '#141e26')]
    F.fins += [caudal(B, 'fork', 8.2, col='#7e9cb6'),
               dorsal(B, .52, .60, 3.6, 'tri', col='#7e9cb6', lean=0.3, n=6),
               dorsal(B, .22, .32, 3.4, 'tri', col='#7e9cb6', lean=0.4, n=6),
               anal(B, .18, .32, 3.0, 'tri', col='#cadcf0'),
               pelvic(B, .54, 3.0, col='#cadcf0'),
               pectoral(B, .74, .32, 4.0, ang=-15, col='#bad0e2')]
    return F

def banded_knifefish():
    # 10. Banded Knifefish: ribbon-like knife, NO dorsal or caudal fin, oblique dark zebra bands, continuous rippling ribbon fin
    P = [(0, .05, -.05), (.06, .20, -.22), (.20, .60, -.62), (.40, .90, -.92), (.60, 1.0, -1.0), (.78, .96, -.98), (.90, .78, -.76), (.97, .48, -.44), (1, .18, -.12)]
    back  = ['#3a2816', '#5e4224', '#8a6238', '#b88c56', '#e0be8c', '#f6e6ce']
    flank = ['#422e1a', '#684a2a', '#987042', '#c69c64', '#e8cc9e', '#f8edd8']
    belly = ['#4a3622', '#725434', '#a47e4e', '#d2ae7a', '#f0dcba', '#faf2e2']
    F = Fish('banded_knifefish', 46, 8.0, P, [(0.36, 0.40, back), (0.84, 0.84, flank), (1.01, 1.01, belly)], tilt=8, eye=(0.88, 0.36, 1, '#7a5a30'))
    B = F.B
    F.marks += [m_bar(B, u, 2.0, .02, .98, '#24160c', lean=0.9) for u in np_r(.14, .78, 8)]
    rib = anal(B, .04, .82, 3.0, 'flat', col='#c69c64', lean=0.0, n=32, amp=0.9)
    rib['wave'] = 3.0
    F.fins += [rib, pectoral(B, .82, .50, 3.2, col='#e8cc9e')]
    return F

SCENE = {
    'banded_cichlid': dict(band=(90, 230), speed=16, fps=8, crowd=70, rest=(0.8, 2.5)),
    'chanchito': dict(band=(110, 240), speed=16, fps=8, crowd=65, rest=(0.8, 2.5)),
    'pike_cichlid': dict(band=(150, 250), speed=22, fps=8, crowd=70, rest=(1.0, 3.0)),
    'lake_chubsucker': dict(band=(150, 250), speed=16, fps=65),
    'redbreast_sunfish': dict(band=(60, 220), speed=18, fps=8, crowd=65),
    'spotted_sunfish': dict(band=(80, 230), speed=16, fps=8, crowd=60),
    'suwannee_bass': dict(band=(100, 240), speed=20, fps=8, crowd=75),
    'three_spot_piau': dict(band=(120, 250), speed=22, fps=9, crowd=65),
    'striped_mullet': dict(band=(10, 150), speed=26, fps=9, crowd=70),
    'banded_knifefish': dict(band=(190, 256), speed=12, fps=8, crowd=70, rest=(1.5, 4.0)),
}
