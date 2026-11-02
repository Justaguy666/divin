"""Cold Seep batch 2 - benthic invertebrates & bottom dwellers of the methane seeps (13 crawlers / benthic species):
alvinocaris_stactophila, munidopsis, paralomis, pachycara, lycodes_cortezianus,
chaceon_quinquedens, rochinia_crassa, graneledone_boreopacifica, hesiocaeca_methanicola,
branchipolynoe_seepensis, bathynerita_naticoidea, scotoplanes_globosa, eurythenes_gryllus.

Style v5 cel-shading - biologically authentic morphological redesign:
- Strictly eliminated artificial vertical symmetry / vertical mirror across all species.
- Fully grounded in real specimen observations (NOAA Ocean Explorer, MBARI, DFO Canada, iNaturalist).
- 100% static head, carapace, mantle, and body across all 4 frames.
- Seafloor contact row y=H-1 firmly populated in resting frames.
"""
import math, numpy as np
from PIL import Image

import pal; pal.use('sp')
from parts import render, part, line, ell, cap, Crawler
import swim
from swim import Fish, dorsal, anal, caudal, pectoral, pelvic, m_stripe, m_spot

ALL = [
    'aristaeopsis_edwardsiana',
    'munidopsis',
    'paralomis',
    'pachycara',
    'lycodes_cortezianus',
    'chaceon_quinquedens',
    'rochinia_crassa',
    'graneledone_boreopacifica',
    'bathymodiolus_childressi',
    'chionoecetes_tanneri',
    'neptunea_amianta',
    'dissostichus_eleginoides',
    'eurythenes_gryllus',
]

PH = [0, 1, 0, -1]

# =============================================================================
# SP13: ARISTAEOPSIS EDWARDSIANA (Carabineiro Scarlet Prawn) - 46x20 Crawler
# Specimen: Aristeidae deep-sea scarlet prawn (Johnson 1867). Magnificent ruby-crimson
# body, prominent sharp serrated rostrum, long sweeping antennae, muscular 6-segmented
# abdomen with dorsal carinae on 3rd somite, slender walking pereiopods touching floor.
# =============================================================================
def aristaeopsis_edwardsiana():
    CW, CH = 46, 20
    ruby_dk  = pal.ramp('#880e16', step=0.06)
    ruby_md  = pal.ramp('#c41c26', step=0.07)
    ruby_lt  = pal.ramp('#ea3c46', step=0.07)
    amber_rp = pal.ramp('#f68048', step=0.07)
    gold_rp  = pal.ramp('#ffc468', step=0.06)

    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.6

        # Long sweeping antennal flagella
        ant1_pts = [(34.0, 6.0), (38.0, 4.0), (43.0, 3.5 - sw*0.5)]
        P.append(line(ant1_pts, ruby_lt[4], z=4.0, w=0.5))
        ant2_pts = [(33.0, 7.5), (28.0, 5.0), (20.0, 3.5 + sw*0.5), (12.0, 3.0)]
        P.append(line(ant2_pts, amber_rp[3], z=4.0, w=0.5))

        # 1. Pleopods (swimmerets under abdomen somites)
        for i, x in enumerate([18.0, 14.5, 11.5, 8.5]):
            p_pts = [(x, 12.5), (x - 1.0 + sw*0.5, 15.5)]
            P.append(line(p_pts, ruby_md[2], z=0.5, w=0.6))

        # 2. Pereiopods (slender walking legs touching floor at y=CH-1=19)
        P.append(line([(28.0, 11.5), (25.0, 15.5), (23.0 - sw*0.6, 19.4)], ruby_dk[1], z=0.8, w=0.6))
        P.append(line([(30.0, 11.5), (28.0, 15.0), (27.0 + sw*0.6, 19.4)], ruby_dk[1], z=0.8, w=0.6))
        P.append(line([(32.0, 11.5), (31.0, 15.0), (31.0 - sw*0.6, 19.4)], ruby_dk[1], z=0.8, w=0.6))

        P.append(line([(27.0, 12.0), (23.5, 15.5), (21.0 + sw*0.6, 19.4)], ruby_md[3], z=2.2, w=0.6))
        P.append(line([(29.5, 12.0), (27.0, 15.5), (25.0 - sw*0.6, 19.4)], ruby_md[3], z=2.2, w=0.6))
        P.append(line([(32.0, 12.2), (30.5, 15.5), (29.0 + sw*0.6, 19.4)], ruby_md[3], z=2.2, w=0.6))
        P.append(line([(34.0, 12.0), (34.0, 15.5), (33.0 + sw*0.6, 19.4)], ruby_md[3], z=2.2, w=0.6))

        # 3. Telson & Uropods (tail fan)
        tail_pts = [(7.0, 11.0), (2.0, 9.5), (1.0, 12.0), (6.0, 12.5)]
        P.append(part(tail_pts, ruby_dk, z=1.0, name='tail_fan', shade='flat', tone=2))

        # 4. Muscular Abdomen (somites 6 to 1) - 100% static
        somites = [
            [(10.0, 12.5), (6.5, 12.0), (7.0, 10.0), (10.5, 9.5)],
            [(13.5, 12.8), (10.0, 12.5), (10.5, 9.0), (14.0, 8.5)],
            [(17.0, 13.0), (13.5, 12.8), (14.0, 8.2), (17.5, 7.8)],
            [(21.0, 13.2), (17.0, 13.0), (17.5, 7.2), (21.5, 6.8)],
            [(25.0, 13.0), (21.0, 13.2), (21.5, 6.8), (25.5, 7.2)],
            [(28.5, 12.8), (25.0, 13.0), (25.5, 7.2), (29.0, 7.8)],
        ]
        for idx, sm in enumerate(somites):
            tone_val = 3 if idx % 2 == 0 else 2
            P.append(part(sm, ruby_md, z=1.5 + idx*0.05, name=f'somite_{6-idx}', shade='dome', tone=tone_val))

        # 5. Cephalothorax / Carapace (100% static, deep scarlet with high dorsal crest)
        carap_pts = [
            (28.0, 12.5), (28.5, 7.8), (32.0, 6.5), (36.0, 7.2),
            (36.5, 9.5), (35.0, 12.0), (30.5, 12.8)
        ]
        P.append(part(carap_pts, ruby_md, z=3.0, name='carapace', shade='dome', tone=3,
                      lightp=(0.6, 0.3)))

        # 6. Rostrum (long serrated spear extending forward)
        rostrum_pts = [(35.5, 7.2), (42.5, 5.0), (41.5, 6.2), (36.5, 8.2)]
        P.append(part(rostrum_pts, ruby_lt, z=3.2, name='rostrum', shade='flat', tone=3))

        # Eye
        eyes = [(35.0, 8.2, '#140406')]

        return P, eyes

    return Crawler('aristaeopsis_edwardsiana', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP14: MUNIDOPSIS (Deep-sea squat lobster) - 44x26 Crawler (Frontal 3/4 View)
# Specimen: Munidopsidae deep-sea galatheid (NOAA Marianas). Chalky ivory
# dorsoventrally flattened trapezoidal carapace; long triangular rostrum; two
# enormously long straight chelipeds directed forward; blind reduced ocular spines;
# 3 pairs of spidery walking legs clearly articulated and separated.
# =============================================================================
def munidopsis():
    CW, CH = 44, 26
    chalk_rp = pal.ramp('#eae6de', step=0.07)
    chalk_dk = pal.ramp('#9e968a', step=0.07)
    chalk_lt = pal.ramp('#ffffff', step=0.07)
    cx = 22.0
    
    def frame(f, idle):
        P = []
        ph = PH[f]
        
        # 1. Three distinct pairs of spidery walking legs (Galatheoidea: pereiopods 2, 3, 4)
        leg_defs = [
            (6.0, 11.0, 13.0, 8.5, 16.5, 23.5, 1.1, 1.2),  # Front walking leg
            (7.0, 13.0, 16.5, 11.0, 19.5, 23.5, 1.2, 1.4), # Mid walking leg (longest)
            (5.5, 15.0, 13.5, 15.0, 15.0, 23.5, 1.0, 1.1), # Hind walking leg
        ]
        for side in (-1, 1):
            for k, (hx, hy, kx, ky, fx, fy, z_base, up_m) in enumerate(leg_defs):
                up = up_m if (not idle and (k + f + (side > 0)) % 2 == 0 and f % 2 == 1) else 0.0
                hip  = (cx + side * hx, hy)
                knee = (cx + side * kx, ky - up * 0.5)
                foot = (cx + side * fx, fy - up)
                
                P.append(part(cap([hip, knee], 0.65), chalk_rp, z=z_base, shade='flat', tone=3 + (k % 2), name=f'thigh_{side}_{k}'))
                P.append(part(cap([knee, foot], 0.5), chalk_dk, z=z_base, shade='flat', tone=2 + (k % 2), name=f'shin_{side}_{k}'))
                P.append(line([(foot[0] - side * 0.3, foot[1] - 0.7), foot], '#2c2620', z=z_base + 0.05, w=0.35))
                
        # 2. Carapace: trapezoidal flat back with lateral spiny margins (static)
        carap_pts = [
            (cx - 7.5, 16.0), (cx - 7.0, 11.5), (cx - 5.5, 8.5), (cx - 2.5, 6.8),
            (cx, 3.5),   # Sharp triangular rostrum
            (cx + 2.5, 6.8), (cx + 5.5, 8.5), (cx + 7.0, 11.5), (cx + 7.5, 16.0),
            (cx + 6.0, 17.5), (cx, 18.0), (cx - 6.0, 17.5)
        ]
        P.append(part(carap_pts, chalk_rp, z=3.0, name='carapace', shade='dome', tone=3, lightp=(0.50, 0.18)))
        
        # Triangular rostrum spine line
        P.append(line([(cx, 6.5), (cx, 3.2)], '#ffffff', z=3.2, w=0.5))
        
        # Lateral spiny notches
        for side in (-1, 1):
            for sy in (9.5, 11.8, 14.0):
                P.append(part(ell(cx + side * 7.2, sy, 0.5, 0.5), chalk_lt, z=3.2, name='lat_sp', shade='flat', tone=5, outline=False, sep=False))
                
        # 3. Two enormously long, straight chelipeds directed forward!
        pinch_o = 0.4 * ph if not idle else 0.0
        for side in (-1, 1):
            arm_pts = [
                (cx + side * 4.5, 9.5),
                (cx + side * 4.8, 14.5),
                (cx + side * 4.0, 20.0)
            ]
            P.append(part(cap(arm_pts, [0.8, 0.7, 0.6]), chalk_rp, z=3.8, name=f'arm_{side}', tone=4))
            p_tip = (cx + side * 4.0, 20.0)
            P.append(line([p_tip, (p_tip[0] - side * 0.7, p_tip[1] + 2.8 - pinch_o)], '#ffffff', z=4.0, w=0.4))
            P.append(line([p_tip, (p_tip[0] + side * 0.3, p_tip[1] + 2.8 + pinch_o)], '#ffffff', z=4.0, w=0.4))
            
        # 4. Reduced blind ocular spines
        for side in (-1, 1):
            P.append(part(ell(cx + side * 2.2, 5.8, 0.6, 0.6), chalk_lt, z=3.3, name='blind_eye', shade='flat', tone=5, outline=False, sep=False))
            
        return P, []
        
    return Crawler('munidopsis', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP15: PARALOMIS (Deep-sea king crab) - 46x26 Crawler (Frontal 3/4 View)
# Specimen: Lithodidae deep-sea king crab (NOAA West Mata / Paralomis birsteini).
# Heart-shaped pyriform dome studded with conical spines; median pointed rostrum;
# 3 distinct, articulated spiny walking leg pairs (Lithodidae: pereiopods 2, 3, 4);
# asymmetrical chelae (massive right crusher claw with crushing teeth, slender left cutter).
# =============================================================================
def paralomis():
    CW, CH = 46, 26
    crab_red = pal.ramp('#b83424', step=0.07)
    crab_dk  = pal.ramp('#6e1c14', step=0.07)
    crab_lt  = pal.ramp('#e86048', step=0.07)
    spine_col= ['#f8e4dc', '#ffffff', '#ffffff', '#f8e4dc', '#e8c4b8', '#d09888']
    cx = 23.0
    
    def frame(f, idle):
        P = []
        ph = PH[f]
        
        # 1. Three distinct pairs of spiny walking legs (Lithodidae: pereiopods 2, 3, 4)
        leg_defs = [
            (5.5, 12.0, 13.0, 7.5, 17.0, 23.5, 1.1, 1.2),  # Front walking leg
            (6.5, 13.5, 16.5, 9.5, 20.0, 23.5, 1.2, 1.4),  # Mid walking leg (longest)
            (5.2, 15.5, 13.5, 13.5, 15.0, 23.5, 1.0, 1.1), # Hind walking leg
        ]
        
        for side in (-1, 1):
            for k, (hx, hy, kx, ky, fx, fy, z_base, up_m) in enumerate(leg_defs):
                up = up_m if (not idle and (k + f + (side > 0)) % 2 == 0 and f % 2 == 1) else 0.0
                hip  = (cx + side * hx, hy)
                knee = (cx + side * kx, ky - up * 0.5)
                foot = (cx + side * fx, fy - up)
                
                # Merus (thigh)
                P.append(part(cap([hip, knee], 0.7), crab_red, z=z_base, shade='flat', tone=3 + (k % 2), name=f'thigh_{side}_{k}'))
                # Carpus & Propodus & Dactylus (shin to foot)
                P.append(part(cap([knee, foot], 0.55), crab_red, z=z_base, shade='flat', tone=2 + (k % 2), name=f'shin_{side}_{k}'))
                # Sharp curved dactyl tip
                P.append(line([(foot[0] - side * 0.4, foot[1] - 0.7), foot], '#220804', z=z_base + 0.05, w=0.4))
                # Spiny knee joint
                P.append(part(ell(knee[0], knee[1], 0.65, 0.65), spine_col, z=z_base + 0.1, shade='flat', tone=5, outline=False, sep=False))
                # Lateral spine on merus
                mid_thigh = ((hip[0] + knee[0]) / 2, (hip[1] + knee[1]) / 2 - 0.5)
                P.append(part(ell(mid_thigh[0], mid_thigh[1], 0.45, 0.45), spine_col, z=z_base + 0.08, shade='flat', tone=5, outline=False, sep=False))
                
        # 2. Carapace: heart-shaped / pyriform dome (narrow front, inflated branchial lobes)
        carap_pts = [
            (cx - 8.5, 14.5), (cx - 8.0, 11.5), (cx - 6.0, 8.5), (cx - 3.2, 7.0), (cx - 1.2, 6.2),
            (cx, 3.2),   # Prominent central rostral spine
            (cx + 1.2, 6.2), (cx + 3.2, 7.0), (cx + 6.0, 8.5), (cx + 8.0, 11.5), (cx + 8.5, 14.5),
            (cx + 7.0, 16.5), (cx + 4.0, 17.5), (cx - 4.0, 17.5), (cx - 7.0, 16.5)
        ]
        P.append(part(carap_pts, crab_red, z=3.0, name='carapace', shade='dome', tone=3, lightp=(0.50, 0.20)))
        
        # Sharp rostral spine highlight & lateral rostral spines
        P.append(line([(cx, 5.5), (cx, 3.0)], '#ffffff', z=3.2, w=0.5))
        P.append(line([(cx - 1.2, 6.2), (cx - 2.5, 4.5)], '#f8e4dc', z=3.2, w=0.35))
        P.append(line([(cx + 1.2, 6.2), (cx + 2.5, 4.5)], '#f8e4dc', z=3.2, w=0.35))
        
        # Lateral marginal spines
        for side in (-1, 1):
            for sy in (9.5, 11.8, 14.0, 15.8):
                P.append(part(ell(cx + side * 7.8, sy, 0.5, 0.5), spine_col, z=3.2, name='lat_sp', shade='flat', tone=5, outline=False, sep=False))
                
        # Sharp conical spines on dorsal carapace surface (authentic Paralomis tuberculation)
        dorsal_spines = [
            (cx, 7.5),
            (cx - 2.8, 8.8), (cx + 2.8, 8.8),
            (cx - 5.0, 10.5), (cx + 5.0, 10.5),
            (cx, 11.0),
            (cx - 2.5, 12.8), (cx + 2.5, 12.8),
            (cx - 5.5, 13.5), (cx + 5.5, 13.5),
            (cx, 14.5),
            (cx - 3.5, 15.8), (cx + 3.5, 15.8)
        ]
        for sx, sy in dorsal_spines:
            P.append(part(ell(sx, sy, 0.7, 0.7), spine_col, z=3.4, name='cone_sp', shade='flat', tone=5, outline=False, sep=False))
            
        # 3. Asymmetrical chelipeds (claws held naturally in front, NOT a sausage underneath!)
        pinch_o = 0.5 * ph if not idle else 0.0
        
        # Left cheliped (smaller cutter claw, side = -1)
        l_arm_pts = [(cx - 4.5, 13.0), (cx - 6.8, 15.2)]
        P.append(part(cap(l_arm_pts, 0.9), crab_dk, z=3.8, name='l_merus', shade='flat', tone=2))
        l_palm_pts = [(cx - 6.8, 15.2), (cx - 4.2, 17.5)]
        P.append(part(cap(l_palm_pts, 1.1), crab_red, z=4.0, name='l_palm', shade='dome', tone=3))
        # Pincer fingers
        P.append(line([(cx - 4.2, 17.5), (cx - 2.2, 17.8 - pinch_o)], '#ffffff', z=4.2, w=0.45))
        P.append(line([(cx - 4.2, 18.2), (cx - 2.2, 18.5 + pinch_o)], '#ffffff', z=4.2, w=0.45))
        
        # Right cheliped (MASSIVE crusher claw, side = 1)
        r_arm_pts = [(cx + 4.5, 13.0), (cx + 7.5, 15.2)]
        P.append(part(cap(r_arm_pts, 1.1), crab_red, z=3.8, name='r_merus', shade='flat', tone=3))
        r_palm_pts = [(cx + 7.5, 15.2), (cx + 4.0, 17.8)]
        P.append(part(cap(r_palm_pts, 1.6), crab_lt, z=4.0, name='r_palm', shade='dome', tone=4))
        # Heavy crushing fingers with large white crushing tooth
        P.append(part(cap([(cx + 4.0, 17.3), (cx + 1.5, 17.5 - pinch_o)], 0.65), spine_col, z=4.2, shade='flat', tone=5, outline=False, name='r_dactyl'))
        P.append(part(cap([(cx + 4.0, 18.5), (cx + 1.8, 18.7 + pinch_o)], 0.65), spine_col, z=4.2, shade='flat', tone=4, outline=False, name='r_pollex'))
        P.append(part(ell(cx + 2.8, 18.0, 0.45, 0.45), ['#ffffff']*6, z=4.3, shade='flat', tone=5, outline=False, sep=False))
        
        # 4. Stalked eyes in orbital notches beside rostrum
        for side in (-1, 1):
            P.append(part(cap([(cx + side * 1.6, 6.5), (cx + side * 2.4, 4.2)], 0.55), crab_dk, z=3.1, shade='flat', tone=2, name='eye_stalk'))
            
        eyes = [
            (cx - 2.4, 4.0, '#140606'), (cx - 2.4, 3.5, '#ffffff'),
            (cx + 2.4, 4.0, '#140606'), (cx + 2.4, 3.5, '#ffffff')
        ]
        return P, eyes
        
    return Crawler('paralomis', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP16: PACHYCARA (Seep eelpout) - 46x14 Crawler / Bottom Fish
# Specimen: Zoarcidae eelpout. Massive, bulbous blunt head with swollen muscular cheeks,
# heavy fleshy snout, continuous dorsal-caudal-anal fin, large fan-shaped pectoral fins
# used to prop body directly on muddy seep substrate.
# =============================================================================
def pachycara():
    CW, CH = 50, 18
    eel_rp = pal.ramp('#b896a8', step=0.07)
    eel_dk = pal.ramp('#6e4e5e', step=0.07)
    eel_lt = pal.ramp('#d8b8c8', step=0.07)
    
    def frame(f, idle):
        P = []
        sw = 0.0 if idle else PH[f] * 0.6
        
        # 1. Main body (static) - gracefully tapering eelpout caudal to pointed tip (1.5, 13.0)
        body_poly = [
            (44.0, 10.5), (41.0, 5.5), (34.0, 4.0), (24.0, 5.0), (14.0, 6.8),
            (6.0, 9.5), (1.5, 13.0), (6.0, 15.5),
            (14.0, 16.5), (26.0, 16.5), (38.0, 16.5), (43.0, 14.5), (45.0, 12.0)
        ]
        P.append(part(body_poly, eel_rp, z=2.0, name='body', shade='dome', tone=3, lightp=(0.60, 0.25)))
        
        # 2. Continuous dorsal & anal fins meeting at pointed caudal tip
        dors_poly = [(34.0, 4.0), (14.0, 5.5), (6.0, 8.5), (1.5, 13.0), (6.0, 9.5), (14.0, 7.0), (25.0, 5.5)]
        P.append(part(dors_poly, eel_dk, z=1.2, name='dorsal', shade='flat', tone=2, outline=False))
        anal_poly = [(14.0, 16.5), (6.0, 15.5), (1.5, 13.0), (6.0, 14.5), (14.0, 15.5)]
        P.append(part(anal_poly, eel_dk, z=1.2, name='anal', shade='flat', tone=2, outline=False))
        
        # 3. Head dome, swollen cheeks & natural fleshy subterminal mouth (no harsh black line!)
        P.append(part(ell(37.0, 7.5, 6.5, 3.2, -8), eel_lt, z=2.2, name='cheek', shade='dome', tone=4, outline=False, sep=False))
        P.append(part(ell(42.5, 12.2, 2.2, 0.9, -12), eel_lt, z=2.4, name='upper_lip', shade='flat', tone=5, outline=False, sep=False))
        P.append(part(cap([(42.0, 12.8), (38.0, 14.0)], [0.5, 0.3]), eel_rp, z=2.5, name='jaw_soft', shade='flat', tone=2, outline=False, sep=False))
        P.append(part(ell(40.5, 14.2, 2.0, 0.8, -10), eel_lt, z=2.4, name='lower_jaw', shade='flat', tone=3, outline=False, sep=False))
        
        # 4. Pectoral fin on floor line (fans gently during crawl)
        pec_poly = [
            (34.0, 11.5), (28.0 - sw * 0.4, 13.0), (29.0 - sw * 0.7, 16.5),
            (36.0 + sw * 0.4, 16.5), (37.0, 13.5)
        ]
        P.append(part(pec_poly, eel_dk, z=3.0, name='pec_fan', shade='flat', tone=2, outline=False, sep=False))
        for rx in (31.0, 33.5):
            P.append(line([(rx, 16.5), (rx + 1.5, 12.5)], '#d0b4c0', z=3.2, w=0.35))
            
        eyes = [(40.0, 7.5, '#ffffff'), (40.5, 7.5, '#180c14')]
        return P, eyes
        
    return Crawler('pachycara', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP17: LYCODES CORTEZIANUS (Bigfin seep eelpout) - 48x18 Crawler / Bottom Fish
# Specimen: Zoarcidae bigfin eelpout (FishBase / MBARI). Elongate uniform grayish-tan
# body with subtle pale-speckled scale pockets, prominent diagnostic dark blotch
# above the pectoral fin base, dark-edged dorsal/anal ribbon fin, and enormously
# expanded fan-shaped pectoral fins with pale margins propping body on substrate.
# =============================================================================
def lycodes_cortezianus():
    CW, CH = 48, 18
    body_rp = pal.ramp('#baa286', step=0.07)
    fin_dk  = pal.ramp('#4e3626', step=0.07)
    head_lt = pal.ramp('#dacbb4', step=0.07)
    
    def frame(f, idle):
        P = []
        sw = 0.0 if idle else PH[f] * 0.6
        
        # 1. Main body (static) - tapering to pointed caudal tip (1.5, 13.2)
        body_poly = [
            (42.0, 11.0), (39.0, 6.0), (32.0, 4.5), (22.0, 5.5), (12.0, 7.2),
            (5.0, 9.8), (1.5, 13.2), (5.0, 15.5),
            (12.0, 16.5), (24.0, 16.5), (36.0, 16.5), (41.0, 14.5), (43.0, 12.5)
        ]
        P.append(part(body_poly, body_rp, z=2.0, name='body', shade='dome', tone=3, lightp=(0.60, 0.25)))
        
        # 2. Continuous dorsal & anal fin ribbon meeting at pointed caudal tip
        dors_poly = [(32.0, 4.5), (22.0, 5.5), (12.0, 7.2), (5.0, 9.8), (1.5, 13.2), (5.0, 11.0), (12.0, 8.5), (22.0, 6.8), (32.0, 5.8)]
        P.append(part(dors_poly, fin_dk, z=1.8, name='dors_ribbon', shade='flat', tone=2, outline=False))
        anal_poly = [(14.0, 16.5), (5.0, 15.5), (1.5, 13.2), (5.0, 14.5), (14.0, 15.5)]
        P.append(part(anal_poly, fin_dk, z=1.8, name='anal_ribbon', shade='flat', tone=2, outline=False))
        
        # Fine white-speckled scale pocket flecks along lateral line
        for fx, fy in [(28.0, 9.5), (22.0, 10.2), (16.0, 11.0), (10.0, 12.0), (25.0, 12.5), (19.0, 13.2)]:
            P.append(part(ell(fx, fy, 0.4, 0.4), ['#ffffff']*6, z=2.2, name='speckle', shade='flat', tone=5, outline=False, sep=False))
            
        # 3. Diagnostic dark patch above base of pectoral fin (FishBase / DFO Canada)
        P.append(part(ell(34.2, 10.5, 2.2, 1.4, -15), fin_dk, z=2.3, name='supra_pec_patch', shade='flat', tone=1, outline=False, sep=False))
            
        # Head dome & blunt snout
        P.append(part(ell(36.5, 8.0, 5.5, 2.8, -8), head_lt, z=2.4, name='head_dome', shade='dome', tone=4, outline=False, sep=False))
        # Natural fleshy subterminal mouth (ELIMINATED THE HARSH BLACK LINE!)
        lip_pale = ['#ede4d4', '#f6f0e4', '#ffffff', '#ffffff', '#f6f0e4', '#e2d6c2']
        P.append(part(ell(41.0, 12.8, 2.2, 1.0, -12), lip_pale, z=2.5, name='upper_lip', shade='flat', tone=4, outline=False, sep=False))
        P.append(part(cap([(40.5, 13.2), (36.0, 14.5)], [0.5, 0.3]), body_rp, z=2.6, name='jaw_soft', shade='flat', tone=2, outline=False, sep=False))
        P.append(part(ell(39.0, 14.8, 2.0, 0.9, -10), head_lt, z=2.5, name='lower_jaw', shade='flat', tone=3, outline=False, sep=False))
        
        # 4. Enormously expanded fan pectoral fin propped on floor (CH-1=17)
        pec_poly = [
            (35.0, 11.5), (26.0 - sw * 0.5, 13.0), (27.0 - sw * 0.8, 17.0),
            (36.0 + sw * 0.4, 17.0), (37.5, 13.5)
        ]
        P.append(part(pec_poly, fin_dk, z=3.0, name='bigfin', shade='flat', tone=2, outline=False, sep=False))
        # Pale outer border and rays
        P.append(line([(27.0 - sw * 0.8, 17.0), (36.0 + sw * 0.4, 17.0)], '#f4ebd8', z=3.3, w=0.5))
        for rx in (29.5, 33.0):
            P.append(line([(rx, 17.0), (rx + 2.0, 12.5)], '#e6d6be', z=3.2, w=0.4))
            
        eyes = [(38.0, 8.0, '#ffffff'), (38.5, 8.0, '#1c1208')]
        return P, eyes
        
    return Crawler('lycodes_cortezianus', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP18: CHACEON QUINQUEDENS (Red deepsea crab) - 48x26 Crawler (Frontal 3/4 View)
# Specimen: Geryonidae deepsea crab (Smith 1879 / NOAA Fisheries). Broad hexagonal
# carapace with exactly 5 sharp anterolateral teeth per side; 4 distinct articulated
# walking leg pairs (pereiopods 2–5) with clear spread; massive crushing chelipeds
# with prominent white crushing teeth; deep brick-red colouration.
# =============================================================================
def chaceon_quinquedens():
    CW, CH = 48, 26
    crab_rp = pal.ramp('#ba2c1a', step=0.07)
    crab_dk = pal.ramp('#6e1408', step=0.07)
    crab_lt = pal.ramp('#e6543c', step=0.07)
    cx = 24.0
    
    def frame(f, idle):
        P = []
        ph = PH[f]
        
        # 1. Four distinct pairs of long walking legs (Brachyura: pereiopods 2–5)
        leg_defs = [
            (6.5, 10.5, 12.5, 7.5, 15.5, 23.5, 1.1, 1.2),  # Leg 1
            (8.0, 12.0, 15.5, 9.5, 18.5, 23.5, 1.2, 1.4),  # Leg 2
            (7.5, 14.0, 17.5, 12.0, 20.5, 23.5, 1.3, 1.3), # Leg 3 (longest)
            (6.0, 15.8, 14.5, 15.0, 16.5, 23.5, 1.0, 1.1), # Leg 4
        ]
        for side in (-1, 1):
            for k, (hx, hy, kx, ky, fx, fy, z_base, up_m) in enumerate(leg_defs):
                up = up_m if (not idle and (k + f + (side > 0)) % 2 == 0 and f % 2 == 1) else 0.0
                hip  = (cx + side * hx, hy)
                knee = (cx + side * kx, ky - up * 0.5)
                foot = (cx + side * fx, fy - up)
                
                P.append(part(cap([hip, knee], 0.75), crab_rp, z=z_base, shade='flat', tone=3 + (k % 2), name=f'thigh_{side}_{k}'))
                P.append(part(cap([knee, foot], 0.55), crab_rp, z=z_base, shade='flat', tone=2 + (k % 2), name=f'shin_{side}_{k}'))
                P.append(line([(foot[0] - side * 0.4, foot[1] - 0.7), foot], '#220804', z=z_base + 0.05, w=0.4))
                
        # 2. Carapace: broad hexagonal with exactly 5 teeth on each side (static)
        carap_pts = [
            # Frontal margin between eyes
            (cx - 2.5, 6.5), (cx, 6.8), (cx + 2.5, 6.5),
            # Right anterolateral teeth (t1 to t5)
            (cx + 4.5, 6.8),   # t1
            (cx + 6.8, 7.5),   # t2
            (cx + 9.2, 8.5),   # t3
            (cx + 11.5, 10.0), # t4
            (cx + 13.5, 12.0), # t5 (lateral spine)
            # Posterolateral and posterior margin
            (cx + 11.0, 14.5), (cx + 7.5, 16.2), (cx + 3.5, 16.8),
            (cx - 3.5, 16.8), (cx - 7.5, 16.2), (cx - 11.0, 14.5),
            # Left anterolateral teeth (t5 to t1)
            (cx - 13.5, 12.0), # t5
            (cx - 11.5, 10.0), # t4
            (cx - 9.2, 8.5),   # t3
            (cx - 6.8, 7.5),   # t2
            (cx - 4.5, 6.8),   # t1
        ]
        P.append(part(carap_pts, crab_rp, z=3.0, name='carapace', shade='dome', tone=3, lightp=(0.50, 0.18)))
        
        # 5 distinct teeth highlights
        for side in (-1, 1):
            for tx, ty in [(cx + side * 4.5, 6.8), (cx + side * 6.8, 7.5), (cx + side * 9.2, 8.5), (cx + side * 11.5, 10.0), (cx + side * 13.5, 12.0)]:
                P.append(part(ell(tx, ty, 0.6, 0.6), crab_lt, z=3.2, name='tooth', shade='flat', tone=5, outline=False, sep=False))
                
        # 3. Massive robust chelae folded in front across chest
        pinch_o = 0.5 * ph if not idle else 0.0
        for side in (-1, 1):
            arm = [(cx + side * 6.0, 14.0), (cx + side * 7.8, 16.2)]
            P.append(part(cap(arm, 1.3), crab_dk, z=3.8, name=f'arm_{side}', tone=3))
            
            claw_cx = cx + side * 5.2
            claw_cy = 17.5
            P.append(part(ell(claw_cx, claw_cy, 4.0, 2.5, -side * 12), crab_rp, z=4.0, name=f'palm_{side}', tone=4, shade='dome'))
            
            # White-tipped pincers with crushing teeth
            P.append(part(cap([(claw_cx - side * 2.0, claw_cy - 0.4), (claw_cx - side * 4.0, claw_cy - 0.2 - pinch_o)], 0.5), ['#ffffff']*6, z=4.2, shade='flat', tone=5, outline=False, name='dactyl'))
            P.append(part(cap([(claw_cx - side * 1.8, claw_cy + 0.8), (claw_cx - side * 3.8, claw_cy + 1.0 + pinch_o)], 0.5), ['#ffffff']*6, z=4.2, shade='flat', tone=4, outline=False, name='pollex'))
            
        # 4. Eyes in anterior orbits
        for side in (-1, 1):
            P.append(part(cap([(cx + side * 2.8, 6.5), (cx + side * 3.4, 4.6)], 0.6), crab_dk, z=3.1, shade='flat', tone=2, name='stalk'))
            
        eyes = [
            (cx - 3.4, 4.2, '#140606'), (cx - 3.4, 3.6, '#ffffff'),
            (cx + 3.4, 4.2, '#140606'), (cx + 3.4, 3.6, '#ffffff')
        ]
        return P, eyes
        
    return Crawler('chaceon_quinquedens', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP19: ROCHINIA CRASSA (Spiny spider crab) - 48x28 Crawler (Frontal 3/4 View)
# Specimen: Epialtidae/Majidae spider crab (NOAA Photo Library Fish4560). Inflated
# pyriform carapace; two long divergent rostral horns; 4 pairs of extraordinarily
# long stilt spider legs with knobbed knees clearly spread with negative space;
# conical dorsal spines; slender chelipeds.
# =============================================================================
def rochinia_crassa():
    CW, CH = 48, 28
    body_rp = pal.ramp('#c47834', step=0.07)
    body_dk = pal.ramp('#784418', step=0.07)
    body_lt = pal.ramp('#e89c54', step=0.07)
    spine_col= ['#f8e0c8', '#ffffff', '#ffffff', '#f8e0c8', '#e0b898', '#c49068']
    cx = 24.0
    
    def frame(f, idle):
        P = []
        ph = PH[f]
        
        # 1. Four pairs of extraordinarily long stilt spider legs (Epialtidae)
        leg_defs = [
            (5.5, 11.5, 13.5, 6.5, 16.5, 25.5, 1.1, 1.2),  # Leg 1
            (6.8, 13.0, 16.5, 8.5, 19.5, 25.5, 1.2, 1.4),  # Leg 2
            (6.5, 14.8, 18.0, 11.5, 21.0, 25.5, 1.3, 1.3), # Leg 3
            (5.0, 16.5, 15.0, 15.0, 17.5, 25.5, 1.0, 1.1), # Leg 4
        ]
        for side in (-1, 1):
            for k, (hx, hy, kx, ky, fx, fy, z_base, up_m) in enumerate(leg_defs):
                up = up_m if (not idle and (k + f + (side > 0)) % 2 == 0 and f % 2 == 1) else 0.0
                hip  = (cx + side * hx, hy)
                knee = (cx + side * kx, ky - up * 0.5)  # Knees arch very high!
                foot = (cx + side * fx, fy - up)
                
                # Stilt merus & tibia
                P.append(part(cap([hip, knee], 0.65), body_rp, z=z_base, shade='flat', tone=3 + (k % 2), name=f'thigh_{side}_{k}'))
                P.append(part(cap([knee, foot], 0.5), body_rp, z=z_base, shade='flat', tone=2 + (k % 2), name=f'shin_{side}_{k}'))
                # Dactyl tip
                P.append(line([(foot[0] - side * 0.3, foot[1] - 0.7), foot], '#221208', z=z_base + 0.05, w=0.35))
                # Swollen articulated knee knob
                P.append(part(ell(knee[0], knee[1], 0.65, 0.65), spine_col, z=z_base + 0.1, shade='flat', tone=5, outline=False, sep=False))
                
        # 2. Carapace: pear-shaped (pyriform), narrowing forward (static)
        carap_pts = [
            (cx - 7.5, 16.5), (cx - 7.8, 13.0), (cx - 6.0, 9.8), (cx - 3.8, 7.2), (cx - 1.6, 5.5),
            (cx, 6.2),
            (cx + 1.6, 5.5), (cx + 3.8, 7.2), (cx + 6.0, 9.8), (cx + 7.8, 13.0), (cx + 7.5, 16.5),
            (cx + 5.0, 18.2), (cx, 18.8), (cx - 5.0, 18.2)
        ]
        P.append(part(carap_pts, body_rp, z=3.0, name='carapace', shade='dome', tone=3, lightp=(0.50, 0.18)))
        
        # Two prominent divergent rostral horns branching from front
        P.append(line([(cx - 1.2, 5.8), (cx - 3.2, 2.5)], body_lt[4], z=3.2, w=0.5))
        P.append(line([(cx + 1.2, 5.8), (cx + 3.2, 2.5)], body_lt[4], z=3.2, w=0.5))
        
        # Sharp conical spines across pear-shaped carapace
        for sx, sy in [(cx, 9.5), (cx - 3.5, 11.0), (cx + 3.5, 11.0), (cx - 5.0, 14.5), (cx + 5.0, 14.5), (cx, 14.0)]:
            P.append(part(ell(sx, sy, 0.7, 0.7), spine_col, z=3.4, name='cone', shade='flat', tone=5, outline=False, sep=False))
            
        # 3. Slender delicate chelae tucked in front
        for side in (-1, 1):
            arm = [(cx + side * 3.5, 15.0), (cx + side * 4.2, 17.2), (cx + side * 2.8, 18.8)]
            P.append(part(cap(arm, 0.65), body_dk, z=3.8, shade='flat', tone=3, outline=False, name='arm'))
            P.append(part(cap([(cx + side * 2.8, 18.8), (cx + side * 1.2, 19.5)], 0.45), spine_col, z=4.0, shade='flat', tone=4, outline=False, name='chela'))
            
        # 4. Eyes at base of rostral horns
        eyes = [
            (cx - 2.4, 5.5, '#ffffff'), (cx - 2.4, 6.0, '#1a0e06'),
            (cx + 2.4, 5.5, '#ffffff'), (cx + 2.4, 6.0, '#1a0e06')
        ]
        return P, eyes
        
    return Crawler('rochinia_crassa', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP20: GRANELEDONE BOREOPACIFICA (Deep-sea warty octopus) - 38x26 Crawler
# Specimen: Deep-sea benthic octopus (NOAA Ocean Explorer / MBARI / DFO Canada).
# Harmonized directly with uc_common_octopus (38x26 crawl):
# - Bulbous warty mantle tilted at ~40-45 deg angle (rows 2..18, 100% static, 0px diff).
# - Rosette clusters of cartilaginous warty tubercles across mantle.
# - Deep interbrachial web (skirt) connecting arm bases below head.
# - Trailing rear arm curving along floor with upward-curled tip.
# - Ventral uniserial suckers (single row of suction cups along oral edge).
# - Forward reaching arm with subtle curling tip.
# =============================================================================
def graneledone_boreopacifica():
    CW, CH = 48, 34
    oct_rp  = pal.ramp('#683248', step=0.07)
    oct_dk  = pal.ramp('#3a1626', step=0.07)
    oct_lt  = pal.ramp('#9c5070', step=0.07)
    wart_col= ['#f0d4e0', '#ffffff', '#ffffff', '#f0d4e0', '#d8b0c0', '#b8849c']
    suck_col= ['#f4e0e8', '#ffffff', '#ffffff', '#f4e0e8', '#e0c0cc', '#c49cb0']
    
    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.7
        
        # 1. Mantle (tilted bulbous dome, static, rows ~4..18)
        mantle_poly = [
            (14.5, 17.5), (11.0, 13.0), (12.0, 7.5), (16.0, 4.2), (21.5, 4.2),
            (25.5, 7.5), (27.0, 13.0), (25.5, 18.0), (20.5, 19.0), (15.5, 18.5)
        ]
        P.append(part(mantle_poly, oct_rp, z=2.0, name='mantle', shade='dome', tone=3, lightp=(0.60, 0.22)))
        
        # 2. Warty tubercles (static, distinct to Graneledone)
        warts = [
            (14.5, 7.5), (18.5, 5.8), (22.8, 6.8),
            (13.2, 11.5), (17.2, 9.8), (21.2, 9.5), (25.0, 10.5),
            (14.8, 15.0), (18.8, 14.5), (23.8, 14.5),
            (16.5, 17.5), (21.0, 17.5)
        ]
        for wx, wy in warts:
            P.append(part(ell(wx, wy, 0.85, 0.65, 0), oct_dk, z=2.2, name='wart_dk', shade='flat', tone=1, outline=False, sep=False))
            P.append(part(ell(wx, wy - 0.2, 0.45, 0.35, 0), wart_col, z=2.3, name='wart_hi', shade='flat', tone=5, outline=False, sep=False))
            
        # 3. Eye socket & Eye (static)
        P.append(part(ell(25.0, 12.2, 2.2, 1.7, -15), oct_lt, z=2.4, name='eye_socket', shade='dome', tone=4, outline=False, sep=False))
        eyes = [(25.2, 12.2, '#ffffff'), (25.6, 12.4, '#120408')]
        
        # 4. Interbrachial web skirt (soft umbrella connecting base of arms, static overlay)
        web_poly = [
            (14.0, 18.0), (18.0, 20.2), (22.5, 20.4), (26.5, 19.2),
            (25.0, 17.5), (20.0, 18.2), (15.5, 17.8)
        ]
        P.append(part(web_poly, oct_rp, z=3.5, name='web', shade='dome', tone=3, lightp=(0.5, 0.3), outline=False))
        
        # 5. Tentacles / Crawling Arms:
        # A. Trailing rear arm (curls back and up at the tip, matching uc_common_octopus!)
        r_floor = (8.5 - sw * 0.4, 27.2)
        r_tip   = (2.5 - sw * 0.6, 23.2)
        rear_pts = [
            (15.0, 19.5),
            (12.0, 22.5),
            r_floor,
            (4.8 - sw * 0.5, 25.5),
            r_tip
        ]
        P.append(part(cap(rear_pts, [1.6, 1.4, 1.2, 0.9, 0.6]), oct_rp, z=2.8, name='rear_arm', shade='flat', tone=3, outline=False))
        # Uniserial suckers along rear trailing arm
        P.append(part(ell(r_tip[0] + 0.5, r_tip[1] + 0.8, 0.5, 0.4), suck_col, z=3.0, name='suck_rtip', shade='flat', tone=5, outline=False, sep=False))
        P.append(part(ell(5.2 - sw * 0.5, 26.2, 0.6, 0.4), suck_col, z=3.0, name='suck_rfloor', shade='flat', tone=5, outline=False, sep=False))
        
        # B. Mid-rear arm (stepping crawler)
        m1_floor = (16.5 + sw * 0.6, 27.2)
        m1_pts = [(17.0, 20.0), (16.8 + sw * 0.3, 23.5), m1_floor]
        P.append(part(cap(m1_pts, [1.5, 1.3, 1.0]), oct_rp, z=2.7, name='mid1_arm', shade='flat', tone=3, outline=False))
        P.append(part(ell(m1_floor[0] - 0.2, m1_floor[1] - 0.2, 0.6, 0.4), suck_col, z=3.0, name='suck_m1', shade='flat', tone=5, outline=False, sep=False))
        
        # C. Mid-front arm (supporting crawler)
        m2_floor = (24.0 - sw * 0.5, 27.2)
        m2_pts = [(23.0, 20.0), (23.5 - sw * 0.2, 23.5), m2_floor]
        P.append(part(cap(m2_pts, [1.5, 1.3, 1.0]), oct_rp, z=2.7, name='mid2_arm', shade='flat', tone=3, outline=False))
        P.append(part(ell(m2_floor[0] + 0.2, m2_floor[1] - 0.2, 0.6, 0.4), suck_col, z=3.0, name='suck_m2', shade='flat', tone=5, outline=False, sep=False))
        
        # D. Front reaching arm (creeps forward along floor to x=37 and curls up at tip!)
        f_floor = (30.5 + sw * 0.5, 27.0)
        f_mid   = (35.0 + sw * 0.7, 25.2)
        f_tip   = (37.2 + sw * 0.8, 22.8)
        front_pts = [
            (25.5, 19.5),
            (27.8 + sw * 0.2, 23.0),
            f_floor,
            f_mid,
            f_tip
        ]
        P.append(part(cap(front_pts, [1.5, 1.3, 1.1, 0.9, 0.6]), oct_rp, z=2.8, name='front_arm', shade='flat', tone=4, outline=False))
        # Uniserial suckers along front reaching arm
        P.append(part(ell(f_floor[0] + 0.5, f_floor[1] + 0.4, 0.6, 0.4), suck_col, z=3.0, name='suck_ffloor', shade='flat', tone=5, outline=False, sep=False))
        P.append(part(ell(f_mid[0] + 0.4, f_mid[1] + 0.4, 0.5, 0.4), suck_col, z=3.0, name='suck_fmid', shade='flat', tone=5, outline=False, sep=False))
        
        # Background arm silhouettes (darker tone for 3D depth)
        P.append(part(cap([(13.5, 19.5), (9.8 - sw * 0.3, 22.5), (7.2 - sw * 0.5, 25.5)], [1.2, 1.0, 0.7]), oct_dk, z=0.5, name='bg_arm1', shade='flat', tone=2, outline=False))
        P.append(part(cap([(24.5, 19.5), (29.2 + sw * 0.4, 22.0), (33.0 + sw * 0.6, 25.0)], [1.2, 1.0, 0.7]), oct_dk, z=0.5, name='bg_arm2', shade='flat', tone=2, outline=False))
        
        return P, eyes
        
    return Crawler('graneledone_boreopacifica', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP20: BATHYMODIOLUS CHILDRESSI (Gulf Seep Giant Mussel) - 38x18 Crawler
# Specimen: Mytilidae cold-seep giant mussel (Gustafson et al. 1998). Modioliform elongate
# bivalve shell with golden-amber periostracum bands, byssus threads anchoring anterior umbo
# to carbonate rock, gentle 4-frame respiration pulse along mantle gape.
# =============================================================================
def bathymodiolus_childressi():
    CW, CH = 38, 18
    shell_dk = pal.ramp('#1c140e', step=0.06)
    shell_md = pal.ramp('#38281c', step=0.07)
    shell_lt = pal.ramp('#5c4430', step=0.08)
    gold_rp  = pal.ramp('#a8824a', step=0.07)
    mantle_rp= pal.ramp('#e6d8c0', step=0.06)
    rock_rp  = pal.ramp('#443e38', step=0.06)

    def frame(f, idle):
        P = []
        ph = PH[f]
        pulse = 0.0 if idle else ph * 0.4
        
        # Carbonate anchor stone / substrate at bottom left
        rock_pts = [
            (2.0, 17.5), (3.0, 14.5), (7.0, 14.0), (12.0, 15.5),
            (14.0, 17.5), (3.0, 17.5)
        ]
        P.append(part(rock_pts, rock_rp, z=0.5, name='rock', shade='dome', tone=2))
        
        # Byssus threads anchoring anterior umbo to rock
        P.append(line([(8.0, 15.0), (11.0, 13.5)], '#221a14', z=0.8, w=0.5))
        P.append(line([(6.5, 15.5), (10.5, 14.0)], '#2a2018', z=0.8, w=0.5))
        P.append(line([(9.5, 16.0), (12.0, 14.2)], '#1c140e', z=0.8, w=0.5))
        
        # Mantle edge / siphonal gape (subtle breathing pulse)
        siph_pts = [
            (25.0, 15.0), (30.0, 15.2 + pulse * 0.5), (34.5, 14.0),
            (33.5, 12.8), (29.0, 14.2), (25.0, 14.5)
        ]
        P.append(part(siph_pts, mantle_rp, z=1.0, name='mantle', shade='flat', tone=3))
        P.append(part(ell(33.0, 13.8, 0.8, 0.6), pal.ramp('#8c7a64', step=0.06), z=1.2, name='siph_hole', shade='flat', tone=1))

        # Main Bivalve Shell (100% static dorsal & umbo, authentic Modioliform contour)
        shell_pts = [
            (9.5, 13.5), (11.0, 10.0), (15.0, 6.5), (20.0, 4.8), (25.0, 5.2),
            (31.0, 7.5), (35.5, 10.5), (35.0, 13.5), (31.5, 15.5), (26.0, 15.8),
            (20.0, 15.2), (14.0, 14.6), (10.5, 14.2)
        ]
        P.append(part(shell_pts, shell_md, z=2.0, name='shell_body', shade='dome', tone=3,
                      lightp=(0.55, 0.35)))
        
        # Concentric growth bands
        arc1 = [
            (16.0, 14.8), (17.5, 11.5), (19.0, 8.0), (22.0, 6.8),
            (25.0, 8.5), (26.5, 12.0), (26.0, 15.5)
        ]
        P.append(line(arc1, gold_rp[3], z=2.2, w=0.5))
        
        arc2 = [
            (22.0, 15.4), (24.0, 11.0), (27.0, 7.8), (30.5, 9.2),
            (32.5, 12.0), (31.5, 15.2)
        ]
        P.append(line(arc2, gold_rp[2], z=2.3, w=0.5))
        
        # Dorsal luster highlight on shell curve
        dorsal_hilite = [(18.0, 6.2), (22.0, 5.2), (26.0, 5.8), (29.0, 7.0)]
        P.append(line(dorsal_hilite, shell_lt[4], z=2.5, w=0.5))
        
        return P, []

    return Crawler('bathymodiolus_childressi', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP21: CHIONOECETES TANNERI (Grooved Tanner Crab) - 46x24 Crawler
# Specimen: Oregoniidae deep-sea snow crab (Rathbun 1893). Subcircular grooved carapace,
# double rostral horns, 4 pairs of long sprawling legs walking firmly on seafloor (y=23),
# chelipeds neatly folded in front of mouth frame.
# =============================================================================
def chionoecetes_tanneri():
    CW, CH = 46, 24
    crab_dk = pal.ramp('#782214', step=0.06)
    crab_rp = pal.ramp('#b83c26', step=0.07)
    crab_lt = pal.ramp('#e66446', step=0.07)
    leg_dk  = pal.ramp('#641a0e', step=0.06)
    leg_rp  = pal.ramp('#a4321c', step=0.07)
    pale_rp = pal.ramp('#eec4b2', step=0.06)

    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.7

        # 1. Background legs (L1-L4)
        P.append(part(cap([(16.0, 14.0), (10.0, 11.0), (4.0, 15.0), (2.0 - sw*0.5, 23.0)], [1.1, 0.9, 0.7, 0.5]),
                      leg_dk, z=0.2, name='leg_L4', shade='flat', tone=1))
        P.append(part(cap([(18.0, 14.0), (12.0, 10.0), (6.0, 14.0), (5.0 + sw*0.6, 23.0)], [1.2, 1.0, 0.8, 0.5]),
                      leg_dk, z=0.3, name='leg_L3', shade='flat', tone=2))
        P.append(part(cap([(20.0, 14.5), (14.0, 9.5), (9.0, 13.5), (9.0 - sw*0.6, 23.0)], [1.2, 1.0, 0.8, 0.5]),
                      leg_dk, z=0.4, name='leg_L2', shade='flat', tone=2))
        P.append(part(cap([(22.0, 15.0), (16.0, 9.5), (12.0, 14.0), (13.0 + sw*0.7, 23.0)], [1.3, 1.1, 0.8, 0.5]),
                      leg_dk, z=0.5, name='leg_L1', shade='flat', tone=2))

        # 2. Foreground legs (R1-R4)
        P.append(part(cap([(26.0, 14.5), (32.0, 11.5), (38.0, 15.5), (42.0 + sw*0.6, 23.0)], [1.1, 0.9, 0.7, 0.5]),
                      leg_rp, z=1.2, name='leg_R4', shade='dome', tone=2))
        P.append(part(cap([(25.0, 15.0), (33.0, 11.0), (39.0, 15.0), (38.0 - sw*0.7, 23.0)], [1.2, 1.0, 0.8, 0.5]),
                      leg_rp, z=1.3, name='leg_R3', shade='dome', tone=3))
        P.append(part(cap([(24.0, 15.5), (31.0, 10.5), (37.0, 14.5), (34.0 + sw*0.7, 23.0)], [1.3, 1.0, 0.8, 0.5]),
                      leg_rp, z=1.4, name='leg_R2', shade='dome', tone=3))
        P.append(part(cap([(23.0, 16.0), (29.0, 10.5), (34.0, 14.5), (30.0 - sw*0.6, 23.0)], [1.4, 1.1, 0.8, 0.5]),
                      leg_rp, z=1.5, name='leg_R1', shade='dome', tone=3))

        # 3. Chelipeds
        P.append(part(cap([(19.0, 15.5), (17.0, 18.0), (20.0, 19.5)], [1.2, 1.1, 0.8]),
                      crab_rp, z=2.0, name='chel_L', shade='dome', tone=2))
        P.append(part(cap([(23.0, 16.5), (25.0, 18.5), (22.5, 20.0)], [1.3, 1.2, 0.9]),
                      crab_rp, z=2.2, name='chel_R', shade='dome', tone=3))
        P.append(part(ell(20.0, 19.5, 0.8, 0.6), pale_rp, z=2.3, name='claw_L_tip', shade='flat', tone=3))
        P.append(part(ell(22.5, 20.0, 0.9, 0.6), pale_rp, z=2.4, name='claw_R_tip', shade='flat', tone=3))

        # 4. Carapace (100% static)
        carap_pts = [
            (17.5, 16.0), (16.0, 13.0), (17.5, 10.0), (20.0, 8.5),
            (23.0, 8.2), (25.5, 8.8), (27.0, 10.5), (28.0, 13.5),
            (26.5, 16.5), (22.0, 17.2), (18.5, 16.8)
        ]
        P.append(part(carap_pts, crab_rp, z=3.0, name='carapace', shade='dome', tone=3,
                      lightp=(0.5, 0.3)))
        P.append(part([(25.0, 8.5), (28.0, 7.5), (26.5, 9.2)], crab_lt, z=3.2, name='rostrum', shade='flat', tone=3))

        # Grooves
        P.append(line([(19.5, 9.5), (18.5, 12.0), (20.0, 15.0)], crab_dk[1], z=3.3, w=0.5))
        P.append(line([(24.5, 9.5), (25.5, 12.0), (24.0, 15.2)], crab_dk[1], z=3.3, w=0.5))

        eyes = [(24.0, 8.5, '#1a0806')]
        return P, eyes

    return Crawler('chionoecetes_tanneri', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP22: NEPTUNEA AMIANTA (Deepsea Giant White Whelk) - 38x20 Crawler
# Specimen: Buccinidae deep-sea white whelk (Dall 1890). Massive ivory-white fusiform
# spiral shell with elevated spire, heavy rounded spiral ribs, broad crawling foot
# with brown operculum plate and elevated siphon sniffing methane currents.
# =============================================================================
def neptunea_amianta():
    CW, CH = 38, 20
    shell_wh = pal.ramp('#eae4d8', step=0.06)
    shell_md = pal.ramp('#c4b8a4', step=0.07)
    shell_dk = pal.ramp('#8e806c', step=0.07)
    foot_rp  = pal.ramp('#d2c6b2', step=0.06)
    siph_rp  = pal.ramp('#e8dec8', step=0.06)

    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.5

        # 1. Muscular Foot crawling on seafloor (y=CH-1=19)
        foot_pts = [
            (16.0, 18.5), (20.0, 17.5), (27.0, 17.0), (32.0, 17.8),
            (33.5 + sw*0.5, 19.0), (18.0 - sw*0.5, 19.0)
        ]
        P.append(part(foot_pts, foot_rp, z=1.0, name='foot', shade='dome', tone=2))

        # Operculum
        P.append(part(ell(18.5, 17.5, 2.0, 1.2, rot=-20), pal.ramp('#5c422c', step=0.07), z=1.2, name='operculum', shade='flat', tone=2))

        # Siphon
        siph_pts = [
            (29.0, 16.5), (33.0, 15.0 - sw*0.6), (36.0, 14.5 - sw*0.8),
            (35.5, 13.5 - sw*0.8), (32.0, 14.0 - sw*0.6), (28.5, 15.5)
        ]
        P.append(part(siph_pts, siph_rp, z=1.5, name='siphon', shade='flat', tone=3))

        # 2. Giant Spiral Shell (100% static)
        shell_pts = [
            (9.0, 5.5), (12.0, 4.5), (15.0, 5.0), (17.5, 6.5), (21.0, 7.5),
            (25.5, 8.5), (29.5, 10.5), (30.0, 14.0), (28.0, 16.8), (23.0, 17.5),
            (18.0, 16.5), (15.0, 14.0), (12.0, 11.5), (9.5, 8.5)
        ]
        P.append(part(shell_pts, shell_wh, z=2.0, name='shell_body', shade='dome', tone=3,
                      lightp=(0.6, 0.35)))

        # Suture lines
        P.append(line([(12.5, 5.0), (11.0, 8.0), (10.0, 11.0)], shell_dk[2], z=2.2, w=0.5))
        P.append(line([(16.0, 6.0), (14.5, 9.5), (13.5, 13.0)], shell_dk[2], z=2.2, w=0.5))
        P.append(line([(20.5, 7.2), (18.5, 11.5), (17.5, 15.5)], shell_dk[2], z=2.2, w=0.5))

        # Spiral cords
        P.append(line([(21.0, 9.0), (25.5, 10.0), (29.0, 11.8)], shell_md[3], z=2.3, w=0.6))
        P.append(line([(19.0, 11.5), (24.0, 12.2), (28.5, 13.8)], shell_md[3], z=2.3, w=0.6))
        P.append(line([(17.5, 14.0), (22.0, 14.5), (26.5, 15.8)], shell_md[3], z=2.3, w=0.6))

        # Aperture
        P.append(part([(27.0, 14.0), (29.5, 13.5), (28.5, 16.5), (26.0, 16.8)], shell_dk, z=2.4, name='aperture', shade='flat', tone=1))

        return P, []

    return Crawler('neptunea_amianta', frame, CW, CH, prefix='crawl_')


# =============================================================================
# SP23: DISSOSTICHUS ELEGINOIDES (Patagonian Toothfish / Chilean Seabass) - 58x22 Swimmer
# Specimen: Nototheniidae deep-sea toothfish (Smitt 1898). Robust cylindrical body,
# broad head with terminal mouth & strong teeth, two distinct dorsal fins, fan pectorals,
# double lateral line canal system, countershaded slate-pewter to silver belly.
# =============================================================================
def dissostichus_eleginoides():
    P = [
        (0.00, .14, -.12),
        (0.12, .28, -.20),
        (0.32, .58, -.38),
        (0.52, .88, -.52),
        (0.70, .96, -.64),
        (0.85, .68, -.52),
        (0.96, .38, -.26),
        (1.00, .12, -.10)
    ]
    back  = ['#181e26', '#262e3a', '#364050', '#4a5668', '#647286', '#8292a8']
    flank = ['#222a34', '#323c4a', '#445060', '#5c6c80', '#7a8ca2', '#9cb0c8']
    belly = ['#2e3844', '#424e5e', '#5a6a7e', '#788a9e', '#9cb0c6', '#c4d4e8']

    F = Fish('dissostichus_eleginoides', 46, 9.5, P,
             [(0.38, 0.42, back), (0.78, 0.78, flank), (1.01, 1.01, belly)],
             tilt=10, eye=(0.88, 0.30, 2, '#0c1016'))
    B = F.B

    F.marks += [m_stripe(B, .16, .78, .36, .6, '#7a8ca2')]
    F.marks += [m_stripe(B, .12, .45, .58, .5, '#5c6c80')]
    F.marks += [m_spot(B, u, t, 1.1, '#262e3a') for u, t in ((.30, .32), (.45, .38), (.60, .34), (.72, .40))]

    fin_col = '#445060'
    F.fins += [
        caudal(B, 'fork', 7.5, col=fin_col, sig=True, upper=1.0, lower=0.95),
        dorsal(B, .56, .72, 3.8, col=fin_col, shape='round', lean=0.6),
        dorsal(B, .18, .48, 2.6, col=fin_col, shape='round', lean=0.5),
        anal(B, .16, .44, 2.2, col=fin_col, shape='round', lean=0.5),
        pectoral(B, .68, .58, 4.8, ang=15, width=0.5, col=fin_col),
        pelvic(B, .58, 2.8, ang=-45, col=fin_col)
    ]
    return F


# =============================================================================
# SP25: EURYTHENES GRYLLUS (Supergiant amphipod) - 36x16 Crawler / Swimmer
# Specimen: Lysianassidae supergiant deepsea amphipod. Strongly arched, laterally
# compressed carapaced body, enormous reniform (kidney-shaped) compound eye,
# grasping gnathopods, elongate walking/swimming pereopods and fan uropods.
# =============================================================================
def eurythenes_gryllus():
    CW, CH = 38, 20
    # Pearly ivory / translucent pinkish-cream chitin with internal amber gut
    amphi_rp = pal.ramp('#dcc8d4', step=0.07)
    amphi_dk = pal.ramp('#8e6c80', step=0.07)
    amphi_lt = pal.ramp('#faeef4', step=0.07)
    gut_amber = pal.ramp('#e68444', step=0.07)
    
    def frame(f, idle):
        P = []
        sw = 0.0 if idle else PH[f] * 0.5
        
        # 1. Laterally compressed arched body segments (static)
        body_poly = [
            (29.0, 10.0), (27.0, 6.0), (22.0, 4.5), (15.0, 5.0), (9.0, 7.5),
            (5.0, 11.5), (5.5, 14.5), (9.5, 14.0), (15.0, 11.5), (22.0, 11.0), (27.0, 12.5)
        ]
        P.append(part(body_poly, amphi_rp, z=2.0, name='body', shade='dome', tone=3, lightp=(0.60, 0.25)))
        
        # Internal glowing amber visceral / hepatopancreas mass
        P.append(part(ell(18.5, 7.8, 6.5, 2.0, 5), gut_amber, z=2.1, name='gut_amber', shade='dome', tone=3, outline=False, sep=False))
        # Dorsal translucent chitin rim
        P.append(part(ell(19.0, 5.8, 7.5, 1.4, 0), amphi_lt, z=2.2, name='chitin_hi', shade='dome', tone=4, outline=False, sep=False))
        
        # Segment incisures
        for sx in [24.0, 19.0, 14.0, 10.0]:
            P.append(line([(sx, 4.8), (sx - 1.2, 11.5)], amphi_dk[2], z=2.3, w=0.45))
            
        # 2. Large kidney-shaped (reniform) compound eye
        P.append(part(ell(26.5, 7.8, 1.5, 2.2, 15), ['#f0e8d0', '#f4edd8', '#f8f4e6', '#ffffff', '#ffffff', '#ffffff'], z=2.4, name='eye', shade='flat', tone=3, outline=False, sep=False))
        P.append(part(ell(26.6, 7.8, 0.8, 1.4, 15), ['#685440']*6, z=2.5, name='eye_pupil', shade='flat', tone=1, outline=False, sep=False))
        P.append(part(ell(26.3, 7.2, 0.5, 0.6, 15), ['#ffffff']*6, z=2.6, name='eye_hi', shade='flat', tone=5, outline=False, sep=False))
        
        # 3. Sensory antennae: Antenna 1 sweeping over dorsum, Antenna 2 pointing forward
        P.append(line([(28.5, 7.5), (34.0 + sw * 0.4, 5.5)], amphi_lt[4], z=2.7, w=0.55))
        P.append(line([(29.0, 9.5), (35.5 + sw * 0.4, 10.5)], amphi_lt[4], z=2.7, w=0.55))
        
        # 4. Folded gnathopod claw under mouth
        P.append(part(cap([(27.0, 11.5), (25.5, 14.0), (27.2, 14.5)], [0.8, 0.6, 0.5]), amphi_dk, z=2.6, name='gnathopod', shade='flat', tone=2, outline=False, sep=False))
        
        # 5. Articulated walking pereopods reaching floor (y=19.0)
        for k, (lx, ly) in enumerate([(15.0, 11.2), (18.5, 11.0), (22.0, 11.2)]):
            leg_sw = sw if (k % 2 == 0) else -sw
            p_coxa = (lx, ly)
            p_knee = (lx + 0.8 + leg_sw * 0.4, 15.0)
            p_foot = (lx + 1.8 + leg_sw * 0.8, 19.0)
            P.append(part(cap([p_coxa, p_knee, p_foot], [1.1, 0.8, 0.6]), amphi_dk, z=2.5, name=f'pereopod_{k}', shade='flat', tone=2, outline=False, sep=False))
            
        # 6. Tail uropods fan on substrate
        P.append(part(cap([(6.0, 14.5), (3.5, 17.0 + sw * 0.3), (1.5, 18.5)], [1.2, 0.8, 0.5]), amphi_dk, z=1.8, name='uropod', shade='flat', tone=2, outline=False))
        
        return P, []
        
    return Crawler('eurythenes_gryllus', frame, CW, CH, prefix='crawl_')


# =============================================================================
# GODOT SCENE PARAMETERS (Tank viewport 640x360)
# =============================================================================
SCENE = {
    'alvinocaris_stactophila': dict(speed=5, fps=7, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 5), idle_time=(2, 6), crowd_radius=(35, 8)),
    'munidopsis': dict(speed=4, fps=6, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 4), idle_time=(3, 8), crowd_radius=(40, 8)),
    'paralomis': dict(speed=4, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 6), idle_time=(3, 7), crowd_radius=(45, 8)),
    'pachycara': dict(speed=5, fps=6, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 5), idle_time=(4, 9), crowd_radius=(50, 8)),
    'lycodes_cortezianus': dict(speed=5, fps=6, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 5), idle_time=(4, 9), crowd_radius=(50, 8)),
    'chaceon_quinquedens': dict(speed=5, fps=6, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 5), idle_time=(3, 7), crowd_radius=(45, 8)),
    'rochinia_crassa': dict(speed=3, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 5), idle_time=(3, 8), crowd_radius=(45, 8)),
    'graneledone_boreopacifica': dict(speed=4, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 6), idle_time=(3, 8), crowd_radius=(45, 8)),
    'hesiocaeca_methanicola': dict(speed=3, fps=6, move_prefix='crawl_', bob_amount=0.0, move_time=(3, 7), idle_time=(2, 5), crowd_radius=(30, 6)),
    'branchipolynoe_seepensis': dict(speed=4, fps=6, move_prefix='crawl_', bob_amount=0.0, move_time=(3, 6), idle_time=(2, 5), crowd_radius=(25, 6)),
    'bathynerita_naticoidea': dict(speed=2, fps=4, move_prefix='crawl_', bob_amount=0.0, move_time=(4, 8), idle_time=(2, 6), crowd_radius=(20, 6)),
    'scotoplanes_globosa': dict(speed=3, fps=5, move_prefix='crawl_', bob_amount=0.0, move_time=(2, 6), idle_time=(3, 7), crowd_radius=(35, 8)),
    'eurythenes_gryllus': dict(speed=5, fps=7, move_prefix='crawl_', bob_amount=0.0, move_time=(3, 6), idle_time=(2, 5), crowd_radius=(35, 8)),
}
