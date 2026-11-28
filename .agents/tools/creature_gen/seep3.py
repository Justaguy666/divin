"""Cold Seep batch 3 - bathyal & hadal specialists of the methane seep biome (6 crawlers + 9 swimmers):
Crawlers (benthic):
giant_isopod, yeti_crab, swimming_sea_cucumber, giant_sea_spider,
venus_flytrap_anemone, giant_chemosynthetic_clam.

Swimmers (pelagic / bathypelagic):
dumbo_octopus, macropinna_microstoma, tiburonia_granrojo, cranchia_scabra,
histioteuthis_bonnellii, eurypharynx_pelecanoides, anoplogaster_cornuta,
chauliodus_sloani, idiacanthus_antrostomus.

Style v5 cel-shading - biologically authentic solid-volume morphological redesign:
- Strictly eliminated artificial vertical symmetry / vertical mirror across all species.
- 100% solid, gapless, continuous body volumes (crawl2 and fish volumetric shading).
- 100% static head/carapace/body for benthic crawlers with solid floor contact y=H-1.
- Authentic bioluminescent photophores, transparent glass organs, and natural fluid undulating gaits.
"""
import math, os, sys
import numpy as np
from PIL import Image

import pal; pal.use('sp')
from parts import render, part, line, ell, cap, Crawler, PartSwimmer

ALL = [
    # 6 Benthic Crawlers
    'giant_isopod',
    'yeti_crab',
    'swimming_sea_cucumber',
    'giant_sea_spider',
    'venus_flytrap_anemone',
    'giant_chemosynthetic_clam',
    # 9 Bathypelagic Swimmers
    'dumbo_octopus',
    'macropinna_microstoma',
    'tiburonia_granrojo',
    'cranchia_scabra',
    'histioteuthis_bonnellii',
    'eurypharynx_pelecanoides',
    'anoplogaster_cornuta',
    'chauliodus_sloani',
    'idiacanthus_antrostomus',
]

PH = [0, 1, 0, -1]

def ramp(base, step=0.08):
    """Natural 6-tone ramp with biological hue-drift and depth."""
    B = pal.lab(base)
    C = math.hypot(B[1], B[2])
    h = math.atan2(B[2], B[1])
    out = []
    for i in range(6):
        d = i - 3
        L = float(np.clip(B[0] + d * step, 0.10, 0.96))
        hh = h + math.radians(-5 * d if d < 0 else 4 * d)
        cc = max(0.01, C * (1 - 0.08 * abs(d)))
        out.append(pal.hexl(np.array([L, cc * math.cos(hh), cc * math.sin(hh)])))
    return out

# =============================================================================
# 1. GIANT ISOPOD (Bathynomus giganteus) - 44x16 Crawler
# =============================================================================
def giant_isopod():
    CW, CH = 44, 18
    iso_body = ramp('#7c748c', step=0.075)
    iso_eye_glint = '#d8d4ec'
    leg_col = ramp('#625c72', step=0.07)

    top = [
        (4.0, 13.0), (7.0, 10.5), (12.0, 8.2), (18.0, 6.8),
        (25.0, 6.4), (32.0, 7.2), (37.0, 9.2), (39.5, 11.5), (39.0, 13.5)
    ]
    bot = [
        (37.5, 14.5), (34.0, 15.0), (28.0, 15.2), (21.0, 15.2),
        (14.0, 15.0), (8.0, 14.5), (4.5, 13.8)
    ]
    body_pts = top + bot

    seg_marks = []
    for sx in [11.0, 15.0, 19.0, 23.0, 27.0, 31.0, 35.0]:
        seg_marks.append((lambda X, Y, x0=sx: (np.abs(X - x0 - (Y - 11.0) * 0.25) < 0.45) & (Y > 6.5) & (Y < 15.0), -1))
    telson_carina = [(lambda X, Y: (Y > 11.2) & (Y < 12.2) & (X < 9.0) & (X > 4.5), 1)]

    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.8

        # Background legs
        for i, lx in enumerate([13.0, 17.0, 21.0, 25.0, 29.0, 33.0]):
            l_sw = sw * (0.6 if i % 2 == 0 else -0.6)
            pts = [(lx, 14.5), (lx - 1.5, 16.2), (lx - 2.5 + l_sw*0.4, 17.4)]
            P.append(part(cap(pts, [0.8, 0.6, 0.4]), leg_col, z=0.2, shade='flat', tone=1))

        # Main solid body mass (volumetric dome shading)
        P.append(part(body_pts, iso_body, z=1.0, name='carapace', shade='dome', tone=3, marks=seg_marks + telson_carina, lightp=(0.65, 0.20)))

        # Epimeral tooth flanges
        for sx in [13.0, 17.0, 21.0, 25.0, 29.0, 33.0]:
            P.append(part([(sx, 14.8), (sx - 1.2, 16.0), (sx + 2.0, 15.0)], iso_body, z=1.1, shade='flat', tone=4))

        # Compound eye
        P.append(part([(34.5, 11.5), (38.0, 11.2), (36.0, 13.5)], iso_body, z=1.2, shade='flat', tone=1))
        P.append(line([(35.5, 11.8), (37.2, 11.6)], iso_eye_glint, z=1.25, w=0.35))

        # Foreground walking legs
        for i, lx in enumerate([14.5, 18.5, 22.5, 26.5, 30.5, 34.5]):
            l_sw = sw * (-0.7 if i % 2 == 0 else 0.7)
            pts = [(lx, 14.8), (lx + 1.2, 16.2), (lx + 0.5 - l_sw*0.5, 17.4)]
            P.append(part(cap(pts, [0.8, 0.6, 0.45]), iso_body, z=1.4, shade='flat', tone=3))

        # Antenna
        P.append(line([(38.5, 13.0), (33.0, 13.8), (27.0, 14.2)], iso_body[2], z=1.5, w=0.35))
        return P, []

    return Crawler('giant_isopod', frame, CW, CH, prefix='crawl_')

# =============================================================================
# 2. YETI CRAB (Kiwa puravida) - 40x20 Crawler
# Anomuran squat lobster: porcelain pear-shaped carapace, acute rostrum,
# elongate chelipeds covered in dense golden-white bacterial setae waving in 4 frames.
# =============================================================================
def yeti_crab():
    CW, CH = 42, 22
    crab_body = ramp('#e8e4dc', step=0.06)
    crab_dk   = ramp('#8c8478', step=0.07)
    setae_col = ramp('#ecdcb8', step=0.065)
    setae_hi  = ramp('#fff6d8', step=0.05)
    leg_col   = ramp('#d0c8b8', step=0.065)

    # 1. Solid teardrop carapace (x=16..36, y=6..16)
    top_carap = [
        (17.0, 15.0), (16.5, 12.0), (19.0, 8.5), (24.0, 6.8),
        (30.0, 7.5), (34.0, 9.8), (36.5, 11.5)  # acute rostrum at (36.5, 11.5)
    ]
    bot_carap = [
        (35.5, 13.5), (31.0, 15.2), (25.0, 15.8), (19.0, 15.5)
    ]
    carap_poly = top_carap + bot_carap

    # Cervical groove and cardiac region markings
    cerv_groove = [(lambda X, Y: (np.abs(X - 25.5 - 0.2*(Y - 11.0)) < 0.45) & (Y > 7.0) & (Y < 15.0), -1)]

    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.8
        claw_wave = ph * 1.2

        # 1. Background Walking Legs (grounded at floor y=21.4)
        for i, lx in enumerate([18.0, 22.0, 26.0]):
            l_sw = sw * (0.6 if i % 2 == 0 else -0.6)
            pts = [(lx, 14.5), (lx - 2.0, 17.5), (lx - 3.5 + l_sw*0.5, 21.4)]
            P.append(part(cap(pts, [0.8, 0.6, 0.45]), crab_dk, z=0.2, shade='flat', tone=2))

        # 2. Background Chelsea / Claw (reaching forward-down)
        bg_arm = [(27.0, 13.5), (32.0, 16.0), (37.0 + claw_wave*0.4, 18.0)]
        P.append(part(cap(bg_arm, [1.2, 1.4, 1.2]), setae_col, z=0.4, shade='flat', tone=3))

        # 3. Solid Carapace
        P.append(part(carap_poly, crab_body, z=1.0, name='carapace', shade='dome', tone=3, marks=cerv_groove, lightp=(0.60, 0.20)))

        # 4. Acute Rostrum highlight
        P.append(part([(34.0, 10.5), (37.0, 11.5), (34.0, 12.5)], crab_body, z=1.1, shade='flat', tone=4))

        # Vestigial unpigmented eyestalks beside rostrum
        P.append(part(ell(33.5, 9.8, 0.8, 0.8), crab_dk, z=1.15, shade='flat', tone=2))

        # 5. Foreground Walking Legs (grounded at floor y=21.4)
        for i, lx in enumerate([20.0, 24.5, 29.0]):
            l_sw = sw * (-0.7 if i % 2 == 0 else 0.7)
            pts = [(lx, 15.0), (lx + 1.8, 17.8), (lx + 0.5 - l_sw*0.6, 21.4)]
            P.append(part(cap(pts, [0.9, 0.7, 0.5]), leg_col, z=1.3, shade='dome', tone=3))

        # 6. Foreground Elongate Chelipeds (shrouded in dense bacterial setae)
        # Merus and carpus
        P.append(part(cap([(29.0, 14.2), (34.0, 15.8)], [1.4, 1.3]), crab_body, z=1.4, shade='flat', tone=3))
        # Propodus (palm) shrouded in golden setae
        palm_pts = [
            (33.5, 15.0), (37.0 + claw_wave*0.5, 16.0), (41.0 + claw_wave*0.8, 17.2),
            (40.0 + claw_wave*0.8, 19.5), (35.0 + claw_wave*0.4, 18.2)
        ]
        P.append(part(palm_pts, setae_col, z=1.5, name='palm', shade='dome', tone=3))
        # Filamentous setae highlights (fuzzy bacterial garden)
        P.append(line([(35.0, 15.5), (39.0 + claw_wave*0.7, 16.5)], setae_hi[4], z=1.55, w=0.4))
        P.append(line([(34.5, 18.0), (38.5 + claw_wave*0.7, 19.0)], setae_hi[4], z=1.55, w=0.4))

        # Dactyl and pollex (fingers)
        P.append(line([(40.5 + claw_wave*0.8, 17.2), (43.0 + claw_wave, 16.5)], crab_body[4], z=1.6, w=0.45))
        P.append(line([(40.0 + claw_wave*0.8, 18.5), (42.5 + claw_wave, 18.8)], crab_body[4], z=1.6, w=0.45))

        return P, []

    return Crawler('yeti_crab', frame, CW, CH, prefix='crawl_')

# =============================================================================
# 3. SWIMMING SEA CUCUMBER (Enypniastes eximia) - 36x22 Crawler
# Translucent wine-red gelatinous body, coiled sediment-filled gut loop inside,
# anterior undulating umbrella veil, twin posterior stabilizer lobes on floor.
# =============================================================================
def swimming_sea_cucumber():
    CW, CH = 38, 24
    wine_body = ramp('#5e1424', step=0.075)
    wine_lit  = ramp('#94243c', step=0.07)
    wine_veil = ramp('#ba3c58', step=0.065)
    gut_col   = ramp('#2c1c12', step=0.06)  # dark sediment gut

    # 1. Translucent barrel body (x=10..32, y=6..18)
    body_poly = [
        (11.0, 14.0), (12.0, 9.5), (17.0, 6.8), (24.0, 6.5),
        (30.0, 8.5), (32.5, 12.5), (31.0, 16.5), (25.0, 18.2), (16.0, 17.8)
    ]

    def frame(f, idle):
        P = []
        ph = PH[f]
        veil_sw = ph * 1.5

        # 1. Visceral coiled gut loop visible INSIDE the body (drawn behind the veil and surface dome)
        # Loop packed with benthic sediment
        gut_pts = [(16.0, 13.5), (21.0, 10.5), (26.0, 11.5), (25.0, 14.5), (19.0, 15.5)]
        P.append(part(cap(gut_pts, [1.4, 1.6, 1.5, 1.4, 1.2]), gut_col, z=0.5, name='gut_loop', shade='flat', tone=2))

        # 2. Posterior stabilizer lobes (touching floor at y=23.4 -> rasterizes to y=23)
        lobe_pts = [(12.0, 16.0), (7.0, 19.5), (5.0, 23.4), (11.0, 23.4), (14.0, 18.0)]
        P.append(part(lobe_pts, wine_body, z=0.7, name='posterior_lobe', shade='dome', tone=2))

        # 3. Main gelatinous body (translucent volumetric wine-red dome)
        P.append(part(body_poly, wine_body, z=1.0, name='gelatinous_body', shade='dome', tone=3, lightp=(0.60, 0.20)))

        # Soft luminous highlight on dorsal jelly wall
        P.append(part(ell(22.0, 8.8, 5.5, 2.2, -8), wine_lit, z=1.1, name='jelly_glint', shade='flat', tone=4))

        # 4. Anterior Umbrella Veil (flaring collar of fused webbed tentacles)
        # Undulates rhythmically like a parachute
        veil_poly = [
            (29.0, 10.0),
            (34.0, 6.0 + veil_sw*0.7),
            (37.5, 8.5 + veil_sw),
            (37.0, 14.5 - veil_sw*0.6),
            (33.0, 17.0 - veil_sw*0.4),
            (29.0, 15.5)
        ]
        P.append(part(veil_poly, wine_veil, z=1.3, name='umbrella_veil', shade='dome', tone=3))

        # Radial web rays along veil
        P.append(line([(29.5, 11.0), (37.0, 8.5 + veil_sw)], wine_lit[4], z=1.35, w=0.35))
        P.append(line([(30.0, 13.0), (37.0, 12.0)], wine_lit[4], z=1.35, w=0.35))
        P.append(line([(29.5, 15.0), (35.0, 16.0 - veil_sw*0.5)], wine_lit[4], z=1.35, w=0.35))

        # Sensory oral tentacles in center of veil
        P.append(part(ell(31.5, 13.2, 1.2, 1.2), wine_lit, z=1.4, shade='flat', tone=4))

        return P, []

    return Crawler('swimming_sea_cucumber', frame, CW, CH, prefix='crawl_')

# =============================================================================
# 4. GIANT SEA SPIDER (Colossendeis colossea) - 44x22 Crawler
# Reduced trunk, downward pyriform proboscis, 8 colossal stilt legs arching high
# with articulated segments, dactyli tips grounded 100% at floor y=H-1.
# =============================================================================
def giant_sea_spider():
    CW, CH = 46, 24
    spider_col = ramp('#9e422c', step=0.075)
    spider_dk  = ramp('#5c1e14', step=0.07)
    node_col   = ramp('#360e0a', step=0.06)

    # 1. Compact Central Trunk (x=17..29, y=10..14)
    trunk_poly = [
        (18.0, 12.5), (20.0, 10.8), (26.0, 10.8), (28.5, 12.0),
        (27.0, 13.8), (21.0, 13.8)
    ]
    # Downward-pointing pyriform proboscis at anterior (x=28..34, y=12..16)
    prob_pts = [(28.0, 12.0), (32.0, 13.2), (34.0, 15.5)]

    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.8

        # 4 Pairs of Colossal Stilt Legs:
        # Leg attachment centers: x = 19.5, 22.0, 24.5, 27.0
        # Legs 1 & 3 swing forward, 2 & 4 swing back in crawl
        leg_data = [
            (19.0, -1, 1),
            (21.5,  1, 2),
            (24.5, -1, 3),
            (27.0,  1, 4)
        ]

        # Background Legs (4 legs)
        for lx, l_dir, idx in leg_data:
            up = (0.8 if l_dir * ph > 0 else 0.0) if not idle else 0.0
            l_sw = sw * l_dir
            hip = (lx - 0.5, 11.2)
            knee = (lx - 4.5 + l_dir * 1.5, 5.0 - up)
            ankle = (lx - 7.0 + l_dir * 3.0 + l_sw*0.5, 16.0)
            toe = (lx - 8.5 + l_dir * 4.0 + l_sw*0.5, 23.4)

            # Segments
            P.append(part(cap([hip, knee], [0.7, 0.55]), spider_dk, z=0.2, shade='flat', tone=2))
            P.append(part(cap([knee, ankle], [0.55, 0.45]), spider_dk, z=0.2, shade='flat', tone=2))
            P.append(part(cap([ankle, toe], [0.45, 0.4]), spider_dk, z=0.2, shade='flat', tone=1))

        # Central Body Trunk & Proboscis
        P.append(part(trunk_poly, spider_col, z=1.0, name='trunk', shade='dome', tone=3))
        P.append(part(cap(prob_pts, [1.4, 1.2, 0.8]), spider_col, z=1.1, name='proboscis', shade='dome', tone=4))
        # Articular lateral tubercles
        for lx, _, _ in leg_data:
            P.append(part(ell(lx, 12.2, 0.7, 0.7), node_col, z=1.05, shade='flat', tone=2))

        # Foreground Legs (4 legs)
        for lx, l_dir, idx in leg_data:
            up = (1.0 if l_dir * ph < 0 else 0.0) if not idle else 0.0
            l_sw = sw * (-l_dir)
            hip = (lx + 0.5, 11.8)
            knee = (lx + 3.5 + l_dir * 2.0, 4.5 - up)
            ankle = (lx + 6.5 + l_dir * 4.0 + l_sw*0.6, 16.0)
            toe = (lx + 8.0 + l_dir * 5.0 + l_sw*0.6, 23.4)

            # Thigh (Femur)
            P.append(part(cap([hip, knee], [0.85, 0.65]), spider_col, z=1.3, shade='dome', tone=3))
            P.append(part(ell(knee[0], knee[1], 0.65, 0.65), node_col, z=1.32, shade='flat', tone=2))
            # Shin (Tibia 1)
            P.append(part(cap([knee, ankle], [0.65, 0.5]), spider_col, z=1.3, shade='dome', tone=3))
            P.append(part(ell(ankle[0], ankle[1], 0.55, 0.55), node_col, z=1.32, shade='flat', tone=2))
            # Tarsus and claw (dactylus) firmly touching floor
            P.append(part(cap([ankle, toe], [0.5, 0.45]), spider_col, z=1.3, shade='flat', tone=4))

        return P, []

    return Crawler('giant_sea_spider', frame, CW, CH, prefix='crawl_')

# =============================================================================
# 5. VENUS FLYTRAP ANEMONE (Actinoscyphia aurelia) - 24x18 Sessile Crawler
# Authigenic carbonate slab rock base, stout fleshy stalk, bivalved cupped disk
# facing the current with fringed marginal tentacles.
# =============================================================================
def venus_flytrap_anemone():
    CW, CH = 26, 20
    anem_body = ramp('#e6cfb8', step=0.07)
    anem_pink = ramp('#d88a7c', step=0.075)
    tent_col  = ramp('#f4e4d4', step=0.05)
    rock_col  = ramp('#3a424e', step=0.065)

    # 1. Authigenic carbonate rock slab at base (x=2..24, y=16..19.4)
    rock_pts = [
        (3.0, 19.4), (2.0, 17.5), (6.0, 16.0), (14.0, 15.5),
        (21.0, 16.2), (24.0, 18.0), (23.0, 19.4)
    ]

    # 2. Solid fleshy stalk rising from rock (x=9..17, y=10..16)
    stalk_poly = [(10.0, 16.0), (10.5, 11.5), (15.5, 11.5), (16.0, 16.0)]

    def frame(f, idle):
        P = []
        ph = PH[f]
        t_sw = ph * 0.7

        # 1. Rock slab base
        P.append(part(rock_pts, rock_col, z=0.5, name='rock_base', shade='dome', tone=2, lightp=(0.55, 0.25)))

        # 2. Stalk
        P.append(part(stalk_poly, anem_body, z=1.0, name='column_stalk', shade='dome', tone=3, lightp=(0.60, 0.20)))

        # 3. Two Concave Cupped Jaw-like Disk Lobes (facing current)
        # Left (posterior) cupped lobe
        left_lobe = [
            (10.5, 11.8), (6.5, 9.5), (4.5, 5.5 + t_sw*0.3),
            (9.0, 4.5 + t_sw*0.2), (12.5, 9.0)
        ]
        P.append(part(left_lobe, anem_pink, z=1.1, name='lobe_left', shade='dome', tone=3))

        # Right (anterior) cupped lobe
        right_lobe = [
            (13.5, 11.8), (17.5, 9.5), (21.5, 5.5 - t_sw*0.3),
            (17.0, 4.5 - t_sw*0.2), (13.5, 9.0)
        ]
        P.append(part(right_lobe, anem_pink, z=1.15, name='lobe_right', shade='dome', tone=4))

        # Oral cavity center (dark slit between lobes)
        P.append(part(ell(13.0, 9.2, 1.8, 1.0), anem_body, z=1.2, shade='flat', tone=1))

        # 4. Fringed Marginal Radial Tentacles (undulating gently)
        # Left fringe
        for tx, ty in [(5.0, 5.5), (7.0, 4.8), (9.0, 4.5), (11.0, 5.2)]:
            P.append(line([(tx, ty + t_sw*0.2), (tx - 1.2, ty - 2.5 + t_sw*0.5)], tent_col[4], z=1.3, w=0.35))

        # Right fringe
        for tx, ty in [(15.0, 5.2), (17.0, 4.5), (19.0, 4.8), (21.0, 5.5)]:
            P.append(line([(tx, ty - t_sw*0.2), (tx + 1.2, ty - 2.5 - t_sw*0.5)], tent_col[4], z=1.35, w=0.35))

        return P, []

    return Crawler('venus_flytrap_anemone', frame, CW, CH, prefix='crawl_')

# =============================================================================
# 6. GIANT CHEMOSYNTHETIC CLAM (Abyssogena phaseoliformis) - 30x14 Sessile Crawler
# Chalky white bivalve shell with concentric lines, dark sulfidic mud mound,
# massive scarlet hemoglobin foot buried in mud, posterior siphons.
# =============================================================================
def giant_chemosynthetic_clam():
    CW, CH = 32, 16
    shell_col = ramp('#f0ede4', step=0.06)
    shell_dk  = ramp('#9c9484', step=0.07)
    foot_red  = ramp('#b81822', step=0.07)
    mud_col   = ramp('#26221c', step=0.065)

    # 1. Dark sulfidic seep mud mound (x=2..30, y=11..15.4)
    mud_pts = [
        (3.0, 15.4), (2.0, 13.5), (8.0, 11.8), (18.0, 11.5),
        (26.0, 12.2), (30.0, 14.0), (29.0, 15.4)
    ]

    # 2. Elongate bean-shaped bivalve shell (x=6..26, y=4..13)
    top_shell = [
        (7.0, 11.5), (6.0, 8.5), (9.0, 5.5), (14.0, 4.2),
        (20.0, 4.5), (24.5, 6.8), (26.0, 9.5)
    ]
    bot_shell = [
        (25.0, 12.0), (20.0, 12.8), (14.0, 12.8), (9.0, 12.2)
    ]
    shell_poly = top_shell + bot_shell

    # Concentric growth line rings
    concentric = [
        (lambda X, Y: (np.abs(((X - 14.0)/6.5)**2 + ((Y - 7.5)/3.2)**2 - 1.0) < 0.18) & (Y > 5.0) & (Y < 12.0), -1),
        (lambda X, Y: (np.abs(((X - 14.0)/4.2)**2 + ((Y - 7.0)/2.0)**2 - 1.0) < 0.22) & (Y > 5.2) & (Y < 10.0), -1)
    ]

    def frame(f, idle):
        P = []
        ph = PH[f]
        s_sw = ph * 0.4

        # 1. Dark sulfidic mud mound
        P.append(part(mud_pts, mud_col, z=0.5, name='mud_mound', shade='dome', tone=2, lightp=(0.55, 0.25)))

        # 2. Thick scarlet hemoglobin foot digging into mud (x=9..17, y=11..15)
        foot_pts = [(10.0, 11.5), (12.0, 13.5), (14.0, 15.4), (16.0, 13.0)]
        P.append(part(cap(foot_pts, [1.4, 1.6, 1.2, 0.8]), foot_red, z=0.8, name='blood_foot', shade='dome', tone=3))

        # 3. Solid bean-shaped shell
        P.append(part(shell_poly, shell_col, z=1.0, name='shell', shade='dome', tone=3, marks=concentric, lightp=(0.60, 0.18)))

        # Umbo (beak) crest
        P.append(part(ell(14.0, 4.6, 1.8, 1.0), shell_col, z=1.1, shade='flat', tone=4))

        # 4. Posterior siphons (at rear shell margin x=24..27, y=8..11)
        # Exhalant and inhalant siphons slightly parted
        P.append(part(cap([(25.0, 8.5), (27.5 + s_sw*0.3, 8.0)], [0.8, 0.6]), foot_red, z=1.2, shade='flat', tone=3))
        P.append(part(cap([(25.5, 10.2), (28.0 + s_sw*0.3, 10.0)], [0.9, 0.7]), foot_red, z=1.2, shade='flat', tone=3))
        # Siphon orifice tips
        P.append(part(ell(27.5 + s_sw*0.3, 8.0, 0.4, 0.4), shell_dk, z=1.25, shade='flat', tone=1))
        P.append(part(ell(28.0 + s_sw*0.3, 10.0, 0.5, 0.5), shell_dk, z=1.25, shade='flat', tone=1))

        return P, []

    return Crawler('giant_chemosynthetic_clam', frame, CW, CH, prefix='crawl_')

# =============================================================================
# 7. DUMBO OCTOPUS (Grimpoteuthis bathypheles) - 34x24 Swimmer
# Soft rounded domed bell mantle, paddle ear fins flapping, umbrella web parachute.
# =============================================================================
def dumbo_octopus():
    CW, CH = 38, 26
    dumbo_dk  = ramp('#2e1224', step=0.065)
    dumbo_md  = ramp('#562244', step=0.07)
    dumbo_lt  = ramp('#843c68', step=0.075)
    dumbo_hi  = ramp('#b86096', step=0.06)
    fin_col   = ramp('#ce82b0', step=0.05)

    def frame(f, idle):
        P = []
        ph = PH[f]
        fin_flap = ph * 2.5
        web_pulse = -ph * 1.5

        # 1. Background Ear Fin (flapping above eye)
        fin_bg = [
            (17.0, 9.0),
            (12.0, 4.5 - fin_flap*0.8),
            (8.5, 6.0 - fin_flap*0.9),
            (13.5, 10.0)
        ]
        P.append(part(fin_bg, dumbo_dk, z=0.3, name='ear_fin_bg', shade='flat', tone=2))

        # 2. Solid Domed Bell Mantle & Head (x=14..32, y=6..18)
        mantle_poly = [
            (15.0, 11.5), (18.0, 7.5), (23.5, 6.5), (29.0, 7.8),
            (32.0, 11.0), (32.0, 15.5), (28.0, 18.0), (21.0, 18.0), (15.0, 15.0)
        ]
        P.append(part(mantle_poly, dumbo_md, z=1.0, name='mantle', shade='dome', tone=3, lightp=(0.65, 0.25)))
        # Velvet highlight on dorsal dome
        P.append(part(ell(24.0, 8.8, 5.0, 2.2, -10), dumbo_hi, z=1.1, name='mantle_glint', shade='flat', tone=4))

        # 3. Webbed Umbrella Parachute (8 arms connected by deep billowing web)
        # Background web
        web_bg = [(20.0, 14.5), (13.0, 13.0 + web_pulse*0.4), (5.0, 11.5 + web_pulse*0.6), (6.0, 15.5 + web_pulse*0.4), (19.0, 17.0)]
        P.append(part(web_bg, dumbo_dk, z=0.5, name='web_bg', shade='flat', tone=1))

        # Foreground umbrella web
        web_fg = [
            (19.0, 13.0),
            (12.0, 11.5 + web_pulse*0.5),
            (4.0, 10.0 + web_pulse*0.7),
            (4.5, 16.0 + web_pulse*0.3),
            (6.5, 21.0 - web_pulse*0.5),
            (14.0, 19.0 - web_pulse*0.3),
            (21.0, 17.5)
        ]
        P.append(part(web_fg, dumbo_lt, z=1.2, name='web_fg', shade='dome', tone=3))

        # Distinct arm ribs along web
        P.append(line([(19.0, 13.5), (4.5, 10.5 + web_pulse*0.7)], dumbo_hi[4], z=1.25, w=0.35))
        P.append(line([(18.0, 15.5), (5.0, 15.5 + web_pulse*0.3)], dumbo_hi[4], z=1.25, w=0.35))
        P.append(line([(19.0, 17.0), (7.0, 20.5 - web_pulse*0.5)], dumbo_hi[4], z=1.25, w=0.35))

        # 4. Foreground Ear Fin (large paddle wing with muscular hinge)
        fin_fg = [
            (18.5, 10.0),
            (13.0, 5.0 + fin_flap),
            (9.5, 7.2 + fin_flap*1.1),
            (15.0, 12.0)
        ]
        P.append(part(fin_fg, fin_col, z=1.5, name='ear_fin_fg', shade='flat', tone=4))
        P.append(part(ell(18.0, 11.0, 1.6, 1.3), dumbo_lt, z=1.52, name='fin_hinge', shade='dome', tone=3))

        # Eye: medium, dark pupil with glint
        eyes = [(22.0, 14.5, '#ffffff'), (22.5, 14.5, '#120810')]

        return P, eyes

    return PartSwimmer('dumbo_octopus', frame, CW, CH, tilt=6.0)

# =============================================================================
# 8. BARRELEYE FISH (Macropinna microstoma) - 42x20 Swimmer
# Solid torpedo body, transparent fluid cranial dome with cyan reflection,
# bright green tubular eyes with glowing lenses, dark snout nares, fan fins.
# =============================================================================
def macropinna_microstoma():
    CW, CH = 44, 22
    body_dk   = ramp('#1c2024', step=0.065)
    body_md   = ramp('#323a42', step=0.07)
    body_lt   = ramp('#525e6a', step=0.075)
    shield_col = ramp('#1e3844', step=0.06)
    lens_glow  = ramp('#28e066', step=0.05)
    fin_col    = ramp('#3a4652', step=0.06)

    # 1. Solid torpedo body (x=7..28, y=7..18)
    body_poly = [
        (8.0, 12.0), (14.0, 8.5), (22.0, 7.8), (28.0, 9.0),
        (28.0, 17.0), (22.0, 17.5), (14.0, 16.5), (8.0, 14.0)
    ]

    # 2. Transparent Cranial Shield (x=27..41, y=5..16)
    # Entire dorsal forehead is covered in a transparent fluid dome
    dome_poly = [
        (27.0, 9.0), (30.0, 6.0), (36.0, 5.5), (40.5, 8.5),
        (41.5, 12.5), (39.0, 15.0), (33.0, 16.0), (27.0, 16.5)
    ]

    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.6

        # 1. Caudal Fin (x=2..8, y=9..17)
        caud = [(8.0, 12.5 + sw), (2.0, 9.0 + sw*1.2), (4.5, 12.5 + sw), (2.0, 16.5 + sw*1.2), (8.0, 13.5 + sw)]
        P.append(part(caud, fin_col, z=0.5, name='caudal', shade='flat', tone=3))

        # 2. Dorsal and Anal Fins
        P.append(part([(17.0, 8.5), (13.0, 6.0 + sw*0.3), (11.0, 9.2 + sw*0.3), (15.0, 9.2)], fin_col, z=0.6, name='dorsal', shade='flat', tone=3))
        P.append(part([(16.0, 16.5), (13.0, 18.8 + sw*0.3), (10.0, 15.5 + sw*0.3), (14.0, 15.5)], fin_col, z=0.6, name='anal', shade='flat', tone=3))

        # 3. Main Torpedo Body (solid volumetric mass)
        P.append(part(body_poly, body_md, z=1.0, name='body', shade='dome', tone=3, lightp=(0.60, 0.25)))
        # Lateral line silvery reflection
        P.append(line([(10.0, 13.0), (26.0, 13.0)], body_lt[4], z=1.1, w=0.35))

        # 4. INTERNAL TUBULAR EYES INSIDE SHIELD (bright emerald green spheres pointing UP)
        # Left tubular eye cylinder & glowing green lens
        P.append(part(cap([(32.5, 13.0), (32.5, 9.0)], [1.5, 1.4]), lens_glow, z=1.2, name='eye_tube_l', shade='dome', tone=4))
        P.append(part(ell(32.5, 8.0, 1.6, 1.2), lens_glow, z=1.25, name='lens_l', shade='flat', tone=5))
        P.append(part(ell(32.5, 7.8, 0.7, 0.5), ramp('#ffffff'), z=1.28, name='lens_glint_l', shade='flat', tone=5))

        # Right tubular eye cylinder & glowing green lens
        P.append(part(cap([(36.5, 13.0), (36.5, 9.5)], [1.5, 1.4]), lens_glow, z=1.2, name='eye_tube_r', shade='dome', tone=3))
        P.append(part(ell(36.5, 8.5, 1.6, 1.2), lens_glow, z=1.25, name='lens_r', shade='flat', tone=4))
        P.append(part(ell(36.5, 8.3, 0.7, 0.5), ramp('#ffffff'), z=1.28, name='lens_glint_r', shade='flat', tone=5))

        # 5. Transparent Cranial Shield Dome
        # Outer refractive cyan contour
        P.append(part(dome_poly, shield_col, z=1.4, name='cranial_shield', shade='dome', tone=3, alpha=160))
        # Cyan highlight reflection on top of the dome
        P.append(line([(31.0, 6.2), (37.0, 5.8), (40.0, 8.0)], '#48d8e6', z=1.45, w=0.4))

        # 6. Snout & Olfactory Nares (dark blunt snout below the shield)
        snout_pts = [(38.0, 12.5), (42.0, 12.5), (41.5, 15.0), (37.5, 15.5)]
        P.append(part(snout_pts, body_dk, z=1.5, name='snout', shade='dome', tone=2))
        # Olfactory nares (two dark nostril spots at snout tip - NOT eyes!)
        P.append(part(ell(41.0, 13.2, 0.5, 0.5), ramp('#06080a'), z=1.55, shade='flat', tone=1))

        # 7. Broad Hovering Pectoral and Pelvic Fins
        P.append(part(cap([(26.0, 16.0), (22.0, 19.5)], [1.4, 0.8]), fin_col, z=1.6, name='pelvic', shade='flat', tone=3))
        P.append(part(cap([(28.0, 14.5), (25.0, 17.5)], [1.5, 0.9]), fin_col, z=1.65, name='pectoral', shade='flat', tone=4))

        return P, []

    return PartSwimmer('macropinna_microstoma', frame, CW, CH, tilt=6.0)

# =============================================================================
# 9. BIG RED JELLY (Tiburonia granrojo) - 30x32 Swimmer
# Hemispherical velvety bordeaux bell, ZERO marginal tentacles, 4 thick oral arms.
# =============================================================================
def tiburonia_granrojo():
    CW, CH = 34, 34
    bell_dk  = ramp('#360c16', step=0.065)
    bell_md  = ramp('#621426', step=0.07)
    bell_lt  = ramp('#922438', step=0.075)
    bell_hi  = ramp('#bc364e', step=0.06)

    # 1. Solid Hemispherical Umbrella Bell (x=5..29, y=4..18)
    bell_top = [
        (5.0, 17.0), (6.0, 11.0), (10.0, 6.5), (17.0, 4.5),
        (24.0, 6.5), (28.0, 11.0), (29.0, 17.0)
    ]
    # Scalloped subumbrella margin
    bell_bot = [
        (28.0, 18.0), (23.0, 18.5), (17.0, 18.8), (11.0, 18.5), (6.0, 18.0)
    ]
    bell_poly = bell_top + bell_bot

    def frame(f, idle):
        P = []
        ph = PH[f]
        pulse = ph * 1.2
        arm_sw = ph * 1.5

        # 1. Background Oral Arms (thick velvety tentacles trailing behind)
        for i, ax in enumerate([12.0, 22.0]):
            arm_pts = [
                (ax, 18.5),
                (ax - 1.0 + arm_sw*0.4, 23.0),
                (ax - 2.5 + arm_sw*0.8, 28.0),
                (ax - 3.5 + arm_sw, 32.5)
            ]
            P.append(part(cap(arm_pts, [1.6, 1.4, 1.2, 0.8]), bell_dk, z=0.5, name=f'arm_bg_{i}', shade='flat', tone=2))

        # 2. Main Hemispherical Umbrella Bell (solid velvety maroon dome)
        P.append(part(bell_poly, bell_md, z=1.0, name='umbrella_bell', shade='dome', tone=3, lightp=(0.55, 0.20)))
        # Velvet highlight on crown
        P.append(part(ell(17.0, 7.5, 6.0, 2.5), bell_hi, z=1.1, name='crown_glint', shade='flat', tone=4))

        # Subumbrella rim band (thick muscular contracting ring)
        P.append(line([(6.5, 17.5), (12.0, 18.2), (17.0, 18.5), (22.0, 18.2), (27.5, 17.5)], bell_lt[4], z=1.2, w=0.4))

        # 3. Foreground Oral Arms (thick fleshy trailing lobes)
        for i, ax in enumerate([15.0, 19.0]):
            arm_pts = [
                (ax, 18.8),
                (ax + 0.5 - arm_sw*0.4, 23.5),
                (ax + 1.5 - arm_sw*0.8, 28.5),
                (ax + 2.0 - arm_sw, 33.0)
            ]
            P.append(part(cap(arm_pts, [1.8, 1.5, 1.2, 0.8]), bell_md, z=1.3, name=f'arm_fg_{i}', shade='dome', tone=3))

        return P, []

    return PartSwimmer('tiburonia_granrojo', frame, CW, CH, tilt=0.0)

# =============================================================================
# 10. COCKATOO GLASS SQUID (Cranchia scabra) - 38x18 Swimmer
# Spherical transparent glass balloon mantle, amber digestive gland, cockatoo crest.
# =============================================================================
def cranchia_scabra():
    CW, CH = 40, 20
    glass_col = ramp('#1c2e36', step=0.06)
    glass_hi  = ramp('#426e80', step=0.065)
    gland_col = ramp('#c87824', step=0.075)  # golden-amber digestive gland
    arm_col   = ramp('#325260', step=0.065)

    def frame(f, idle):
        P = []
        ph = PH[f]
        crest_sw = ph * 0.8

        # 1. Internal Spindle-shaped Golden Digestive Gland (visible in center of balloon)
        P.append(part(ell(20.0, 10.0, 4.0, 1.8, 8), gland_col, z=0.5, name='digestive_gland', shade='dome', tone=4))

        # 2. Spherical Glass Balloon Mantle (x=10..30, y=3..17)
        P.append(part(ell(20.0, 10.0, 9.5, 6.8), glass_col, z=1.0, name='balloon_mantle', shade='dome', tone=3, alpha=180))

        # Glass surface highlight reflections (glistening spherical balloon)
        P.append(part(ell(20.0, 5.5, 5.5, 1.4), glass_hi, z=1.1, name='glass_glint_top', shade='flat', tone=4))
        P.append(line([(12.0, 10.0), (14.0, 6.5)], '#6ec6e0', z=1.15, w=0.35))

        # Cartilaginous tubercles (spiky points on mantle surface)
        for tx, ty in [(15.0, 6.0), (22.0, 5.2), (26.0, 7.5), (14.0, 13.5), (25.0, 13.0)]:
            P.append(part(ell(tx, ty, 0.45, 0.45), ramp('#ffffff'), z=1.2, shade='flat', tone=5))

        # 3. Head and Globular Eyes with ventral photophore spots (x=29..33, y=8..12)
        P.append(part(ell(30.0, 10.0, 2.2, 2.0), glass_col, z=1.3, shade='dome', tone=3))
        # Photophores under eyes
        P.append(part(ell(30.5, 11.5, 0.5, 0.5), ramp('#38f088'), z=1.35, shade='flat', tone=5))

        eyes = [(30.0, 9.2, '#ffffff'), (30.5, 9.2, '#0c1014')]

        # 4. Cockatoo Crest Arms (curling upward over the head like a parrot crest)
        crest1 = [(31.0, 9.0), (33.5, 6.0 + crest_sw*0.4), (32.0, 3.5 + crest_sw*0.7)]
        P.append(part(cap(crest1, [0.8, 0.6, 0.4]), arm_col, z=1.4, name='crest_arm1', shade='flat', tone=3))

        crest2 = [(32.0, 10.0), (35.0, 7.5 + crest_sw*0.3), (35.5, 4.5 + crest_sw*0.6)]
        P.append(part(cap(crest2, [0.7, 0.5, 0.4]), arm_col, z=1.4, name='crest_arm2', shade='flat', tone=4))

        # 5. Small Posterior Apex Fins (at rear apex x=10)
        P.append(part(ell(10.0, 10.0, 1.8, 1.2), glass_col, z=0.9, shade='flat', tone=3))

        return P, eyes

    return PartSwimmer('cranchia_scabra', frame, CW, CH, tilt=8.0)

# =============================================================================
# 11. COCKEYED SQUID (Histioteuthis bonnellii) - 42x24 Swimmer
# Conical crimson mantle, jeweled photophores, extreme eye dimorphism (giant green vs small dark).
# =============================================================================
def histioteuthis_bonnellii():
    CW, CH = 44, 26
    squid_dk  = ramp('#3e1026', step=0.065)
    squid_md  = ramp('#721c46', step=0.07)
    squid_lt  = ramp('#a82e66', step=0.075)
    squid_hi  = ramp('#d6488a', step=0.06)
    ruby_pt   = ramp('#ff2438', step=0.05)
    gold_pt   = ramp('#ffcc36', step=0.05)

    # 1. Solid Conical Mantle (x=6..26, y=6..18)
    mantle_poly = [
        (7.0, 12.5), (12.0, 8.5), (19.0, 6.8), (26.0, 7.8),
        (26.0, 16.5), (19.0, 17.5), (12.0, 15.5)
    ]

    def frame(f, idle):
        P = []
        ph = PH[f]
        arm_sw = ph * 1.2

        # 1. Apex Fins (paddle fins at posterior apex x=6..11)
        P.append(part(ell(9.0, 8.0, 3.0, 1.6, -15), squid_md, z=0.8, shade='flat', tone=3))
        P.append(part(ell(9.0, 16.0, 3.0, 1.6, 15), squid_md, z=0.8, shade='flat', tone=3))

        # 2. Main Conical Mantle
        P.append(part(mantle_poly, squid_md, z=1.0, name='mantle', shade='dome', tone=3, lightp=(0.60, 0.25)))
        P.append(part(ell(18.0, 8.8, 5.0, 1.8, -6), squid_hi, z=1.05, shade='flat', tone=4))

        # 3. Constellation of Jeweled Photophores (ruby and gold glowing spots)
        for px, py in [(12.0, 11.0), (15.0, 14.0), (18.0, 10.5), (19.0, 15.0), (22.0, 12.0), (24.0, 15.5)]:
            P.append(part(ell(px, py, 0.45, 0.45), ruby_pt, z=1.1, shade='flat', tone=5))
        for px, py in [(13.5, 13.5), (16.5, 9.5), (20.5, 13.5), (24.0, 9.5)]:
            P.append(part(ell(px, py, 0.4, 0.4), gold_pt, z=1.1, shade='flat', tone=5))

        # 4. Head & EXTREME EYE ASYMMETRY (defining trait!)
        P.append(part(ell(27.5, 12.0, 2.5, 3.2), squid_dk, z=1.2, shade='dome', tone=2))

        # LEFT EYE: GIANT, BULGING, UPWARD-LOOKING GREEN GLOBE (with yellow filter)
        P.append(part(ell(27.0, 8.5, 2.2, 2.2), ramp('#18d048'), z=1.3, name='giant_left_eye', shade='dome', tone=4))
        P.append(part(ell(27.0, 8.5, 1.1, 1.1), ramp('#f0f844'), z=1.35, shade='flat', tone=5))
        P.append(part(ell(27.3, 8.2, 0.5, 0.5), ramp('#ffffff'), z=1.38, shade='flat', tone=5))

        # RIGHT EYE: SMALL, DARK, DOWNWARD-FACING
        P.append(part(ell(28.5, 15.0, 1.0, 1.0), ramp('#0a0812'), z=1.3, name='small_right_eye', shade='flat', tone=1))
        P.append(part(ell(28.5, 15.0, 0.35, 0.35), ramp('#ffffff'), z=1.35, shade='flat', tone=5))

        # 5. Stout Arms United by Deep Umbrella Web (x=28..42)
        arm_top = [(28.0, 10.0), (34.0, 8.5 + arm_sw*0.4), (40.0, 7.5 + arm_sw*0.7)]
        P.append(part(cap(arm_top, [1.3, 1.0, 0.6]), squid_lt, z=1.2, shade='dome', tone=3))

        arm_mid = [(29.0, 12.5), (35.0, 12.5 + arm_sw*0.2), (41.0, 12.5 + arm_sw*0.4)]
        P.append(part(cap(arm_mid, [1.4, 1.1, 0.6]), squid_lt, z=1.25, shade='dome', tone=3))

        arm_bot = [(28.0, 14.5), (34.0, 16.0 - arm_sw*0.4), (39.0, 18.0 - arm_sw*0.7)]
        P.append(part(cap(arm_bot, [1.3, 1.0, 0.6]), squid_lt, z=1.2, shade='dome', tone=3))

        # Webbing between arms
        web_pts = [(29.0, 10.5), (35.0, 11.0 + arm_sw*0.3), (35.0, 14.5 - arm_sw*0.2), (29.0, 14.5)]
        P.append(part(web_pts, squid_md, z=1.15, shade='flat', tone=3))

        return P, []

    return PartSwimmer('histioteuthis_bonnellii', frame, CW, CH, tilt=8.0)

# =============================================================================
# 12. PELICAN EEL (Eurypharynx pelecanoides) - 74x18 Swimmer
# Tiny skull with snout-tip eyes, gigantic lower jaw with elastic red/black pouch throat,
# long slender whiplike ribbon tail with caudal red photophore.
# =============================================================================
def eurypharynx_pelecanoides():
    CW, CH = 76, 20
    eel_dk   = ramp('#121218', step=0.065)
    eel_md   = ramp('#22242e', step=0.07)
    eel_lt   = ramp('#3a3e4e', step=0.075)
    pouch_rd = ramp('#781422', step=0.075)
    pouch_lt = ramp('#ac2236', step=0.07)
    lure_glow = ramp('#ff2a44', step=0.05)

    def frame(f, idle):
        P = []
        ph = PH[f]
        ang = ph * (math.pi / 2.0)
        # Sinusoidal traveling wave along tail
        w1 = math.sin(ang) * 1.5
        w2 = math.sin(ang - 1.2) * 2.0
        w3 = math.sin(ang - 2.4) * 2.2

        # 1. Slender Ribbon Whiplike Tail (x=2..44, y=8..14)
        tail_pts = [
            (3.0, 11.0 + w3),
            (10.0, 11.0 + w2),
            (20.0, 11.0 + w1),
            (32.0, 11.0 + w1*0.5),
            (44.0, 11.0)
        ]
        P.append(part(cap(tail_pts, [0.4, 0.6, 0.9, 1.3, 1.8]), eel_md, z=0.8, name='whiplike_tail', shade='dome', tone=3))

        # Delicate fin fold along tail
        P.append(line([(6.0, 10.2 + w2), (40.0, 10.2)], eel_lt[2], z=0.75, w=0.35))
        P.append(line([(6.0, 11.8 + w2), (40.0, 11.8)], eel_lt[2], z=0.75, w=0.35))

        # Caudal bioluminescent lure organ (pink-red glowing photophore at tip)
        P.append(part(ell(3.0, 11.0 + w3, 1.2, 1.0), lure_glow, z=1.5, name='caudal_lure', shade='flat', tone=5))
        P.append(part(ell(2.8, 11.0 + w3, 0.5, 0.5), ramp('#ffffff'), z=1.55, shade='flat', tone=5))

        # 2. Distensible Pelican Pouch Throat (huge elastic membrane x=42..72, y=9..17)
        pouch_poly = [
            (44.0, 11.0), (48.0, 14.5), (56.0, 17.0), (66.0, 16.5),
            (72.0, 13.0), (66.0, 11.5), (55.0, 11.0)
        ]
        P.append(part(pouch_poly, pouch_rd, z=0.9, name='pouch_throat', shade='dome', tone=3, lightp=(0.60, 0.30)))
        # Pouch stretch veins
        P.append(line([(52.0, 13.0), (62.0, 15.5)], pouch_lt[4], z=0.95, w=0.35))
        P.append(line([(58.0, 12.0), (67.0, 14.5)], pouch_lt[4], z=0.95, w=0.35))

        # 3. Tiny Skull & Upper Maxilla (at very front snout tip x=68..74, y=9..12)
        skull_pts = [(66.0, 11.0), (69.0, 9.5), (73.5, 10.5), (71.0, 11.8), (66.0, 11.5)]
        P.append(part(skull_pts, eel_md, z=1.2, name='tiny_skull', shade='dome', tone=3))

        # Microscopic degenerate eye at snout tip
        eyes = [(72.0, 10.2, '#ffffff'), (72.5, 10.2, '#06060c')]

        # 4. Massive Lower Mandible (sweeps from skull 73,11 all the way back to hinge 44,11!)
        mandible_pts = [(73.5, 11.0), (68.0, 14.5), (58.0, 16.8), (48.0, 14.8), (44.0, 11.0)]
        P.append(part(cap(mandible_pts, [0.6, 0.7, 0.8, 0.7, 0.6]), eel_lt, z=1.3, name='mandible_rod', shade='flat', tone=4))

        # Fine teeth hints along jaw
        P.append(line([(72.0, 11.2), (71.0, 12.5)], '#ffffff', z=1.4, w=0.35))
        P.append(line([(68.0, 13.5), (67.0, 14.5)], '#ffffff', z=1.4, w=0.35))

        return P, eyes

    return PartSwimmer('eurypharynx_pelecanoides', frame, CW, CH, tilt=4.0)

# =============================================================================
# 13. FANGTOOTH (Anoplogaster cornuta) - 44x20 Swimmer (Verified Pilot)
# Massive sculptured bony head, colossal needle fangs, deep compressed body.
# =============================================================================
def anoplogaster_cornuta():
    CW, CH = 46, 24
    fang_body = ramp('#2a2634', step=0.07)
    fang_ridge = '#544c66'
    fin_col = ramp('#322e3e', step=0.06)

    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.7

        # 1. Caudal Fin
        caud = [(10.0, 13.5 + sw), (3.0, 9.5 + sw*1.2), (6.0, 13.5 + sw), (3.0, 17.5 + sw*1.2), (10.0, 14.5 + sw)]
        P.append(part(caud, fin_col, z=0.5, name='caudal', shade='flat', tone=3))

        # 2. Dorsal and Anal Fins
        dors = [(26.0, 8.5), (20.0, 5.0 + sw*0.3), (17.0, 10.0 + sw*0.3), (23.0, 10.2)]
        P.append(part(dors, fin_col, z=0.6, name='dorsal', shade='flat', tone=3))
        P.append(line([(20.0, 5.0 + sw*0.3), (21.5, 9.5)], fang_ridge, z=0.65, w=0.35))

        anal = [(22.0, 18.5), (18.0, 22.0 + sw*0.3), (14.0, 17.5 + sw*0.3), (18.0, 17.2)]
        P.append(part(anal, fin_col, z=0.6, name='anal', shade='flat', tone=3))

        # 3. Solid Body & Cranium
        body_head_poly = [
            (10.0, 13.0 + sw), (17.0, 10.0), (25.0, 8.0), (33.0, 7.0),
            (39.0, 7.8), (42.0, 10.5), (41.2, 13.2), (34.0, 13.8),
            (28.0, 16.0), (25.0, 19.2), (19.0, 18.8), (14.0, 16.5), (10.0, 14.0 + sw)
        ]
        head_sculpture = [
            (lambda X, Y: (np.abs(Y - 9.2 - 0.1*(X - 35.0)) < 0.45) & (X > 30.0) & (X < 39.0), fang_ridge),
            (lambda X, Y: (np.abs(X - 34.0 - 0.2*(Y - 11.0)) < 0.45) & (Y > 9.5) & (Y < 13.0), -1)
        ]
        P.append(part(body_head_poly, fang_body, z=1.0, name='body_and_cranium', shade='dome', tone=3, marks=head_sculpture, lightp=(0.60, 0.22)))

        # Eye: high on forehead
        eyes = [(36.0, 9.2, '#ffffff'), (36.5, 9.2, '#0c0a12')]

        # 4. Massive Lower Jaw
        mandible_pts = [(28.0, 16.0), (32.0, 19.8), (38.0, 20.2), (42.5, 16.2), (41.5, 14.8), (34.0, 15.2)]
        P.append(part(mandible_pts, fang_body, z=1.3, name='mandible', shade='dome', tone=4))

        # 5. Colossal Needle Fangs
        P.append(line([(41.8, 15.2), (40.8, 8.2)], '#ffffff', z=1.6, w=0.45))
        P.append(line([(37.5, 16.0), (37.0, 11.0)], '#ffffff', z=1.6, w=0.4))
        P.append(line([(40.5, 13.0), (40.2, 17.5)], '#ffffff', z=1.6, w=0.4))

        # 6. Pectoral Fin
        P.append(part(cap([(26.0, 15.0), (22.5, 17.2)], [1.1, 0.6]), fin_col, z=1.5, name='pectoral', shade='flat', tone=3))

        return P, eyes

    return PartSwimmer('anoplogaster_cornuta', frame, CW, CH, tilt=8.0)

# =============================================================================
# 14. SLOANE'S VIPERFISH (Chauliodus sloani) - 56x20 Swimmer
# Slender body, silver hex scale markings, fangs curved outside mouth, arching dorsal whip lure.
# =============================================================================
def chauliodus_sloani():
    CW, CH = 58, 22
    vip_body = ramp('#2a323c', step=0.07)
    vip_lt   = ramp('#526072', step=0.075)
    vip_hi   = ramp('#8a9cb4', step=0.06)
    lure_glow = ramp('#38f0d8', step=0.05)
    fin_col  = ramp('#36404c', step=0.06)

    def frame(f, idle):
        P = []
        ph = PH[f]
        sw = 0.0 if idle else ph * 0.7
        l_sw = ph * 1.5

        # 1. Caudal Fin (x=3..9, y=9..15)
        caud = [(9.0, 12.0 + sw), (3.0, 8.5 + sw*1.2), (5.5, 12.0 + sw), (3.0, 15.5 + sw*1.2), (9.0, 13.0 + sw)]
        P.append(part(caud, fin_col, z=0.5, name='caudal', shade='flat', tone=3))

        # 2. Clustered Posterior Dorsal and Anal Fins
        P.append(part([(17.0, 10.5), (13.0, 7.8 + sw*0.3), (10.0, 11.2 + sw*0.3), (14.0, 11.2)], fin_col, z=0.6, name='dorsal', shade='flat', tone=3))
        P.append(part([(16.0, 13.5), (13.0, 16.0 + sw*0.3), (10.0, 13.0 + sw*0.3), (14.0, 13.0)], fin_col, z=0.6, name='anal', shade='flat', tone=3))

        # 3. Solid Slender Body (x=8..44, y=9..15)
        body_pts = [
            (8.0, 11.5 + sw), (18.0, 10.2), (30.0, 9.8), (44.0, 9.5),
            (44.0, 14.5), (30.0, 14.2), (18.0, 13.8), (8.0, 13.5 + sw)
        ]
        # Hexagonal silver scale crosshatch markings
        scales = [
            (lambda X, Y: (np.abs((X + 0.6*Y) % 3.0 - 1.5) < 0.35) & (X > 14.0) & (X < 42.0) & (Y > 10.0) & (Y < 14.0), vip_hi[4])
        ]
        P.append(part(body_pts, vip_body, z=1.0, name='body', shade='dome', tone=3, marks=scales, lightp=(0.60, 0.25)))

        # 4. Cranium & Head (x=44..55, y=7..15)
        cranium_pts = [
            (44.0, 9.5), (47.0, 7.8), (51.5, 7.8), (54.5, 9.5),
            (53.0, 11.5), (48.0, 11.5), (44.0, 11.0)
        ]
        P.append(part(cranium_pts, vip_body, z=1.2, name='cranium', shade='dome', tone=3))

        eyes = [(50.0, 8.8, '#ffffff'), (50.5, 8.8, '#080c10')]

        # 5. Lower Mandible (deep curved bar extending forward past snout!)
        mandible_pts = [(44.0, 11.5), (48.0, 14.8), (53.0, 15.0), (56.0, 12.0)]
        P.append(part(cap(mandible_pts, [0.8, 0.7, 0.6, 0.5]), vip_lt, z=1.3, name='mandible', shade='flat', tone=4))

        # 6. ENORMOUS CURVED FANGS IMPALING OUTSIDE MOUTH!
        # Lower colossal fang: starts at chin (55.5, 12.0) and curves UP AND BACK OVER SNOUT TO (53.0, 6.5)!
        P.append(line([(55.5, 12.0), (54.5, 8.5), (53.0, 6.5)], '#ffffff', z=1.6, w=0.45))
        # Secondary lower fangs
        P.append(line([(51.5, 14.2), (50.5, 10.5)], '#ffffff', z=1.6, w=0.4))
        P.append(line([(47.5, 13.5), (47.0, 11.0)], '#ffffff', z=1.6, w=0.35))

        # Upper fangs (curving down past mandible)
        P.append(line([(54.0, 10.2), (54.5, 14.5)], '#ffffff', z=1.6, w=0.4))
        P.append(line([(49.0, 11.5), (49.5, 15.0)], '#ffffff', z=1.6, w=0.35))

        # 7. HIGH ARCHING DORSAL RAY WHIP LURE
        # Originates at dorsal neck (46.0, 7.8) and arches forward over the snout!
        lure_pts = [
            (46.0, 7.8),
            (48.0 + l_sw*0.2, 4.5),
            (52.0 + l_sw*0.5, 3.2),
            (56.0 + l_sw*0.8, 3.8),
            (58.5 + l_sw, 6.0)
        ]
        P.append(part(cap(lure_pts, [0.45, 0.4, 0.35, 0.3, 0.3]), vip_hi, z=1.4, name='whip_lure', shade='flat', tone=4))
        # Glowing cyan lure bulb at tip
        lx, ly = 58.5 + l_sw, 6.0
        P.append(part(ell(lx, ly, 1.2, 1.2), lure_glow, z=1.5, name='lure_bulb', shade='flat', tone=5))
        P.append(part(ell(lx, ly, 0.5, 0.5), ramp('#ffffff'), z=1.55, shade='flat', tone=5))

        # 8. Ventral photophore row along belly
        for px in range(16, 44, 3):
            P.append(part(ell(px, 14.2, 0.4, 0.4), lure_glow, z=1.1, shade='flat', tone=5))

        return P, eyes

    return PartSwimmer('chauliodus_sloani', frame, CW, CH, tilt=6.0)

# =============================================================================
# 15. BLACK DRAGONFISH (Idiacanthus antrostomus) - 60x18 Swimmer
# Serpentine ribbon body, luminous chin barbel with glowing lure bulb, razor fangs.
# =============================================================================
def idiacanthus_antrostomus():
    CW, CH = 62, 20
    drag_dk   = ramp('#0c0a10', step=0.06)
    drag_md   = ramp('#1a1622', step=0.065)
    drag_lt   = ramp('#322c3e', step=0.07)
    lure_glow = ramp('#24e4d0', step=0.05)
    lure_pink = ramp('#f03c68', step=0.05)
    barbel_col = ramp('#d8d4e4', step=0.06)

    def frame(f, idle):
        P = []
        ph = PH[f]
        ang = ph * (math.pi / 2.0)
        w1 = math.sin(ang) * 1.0
        w2 = math.sin(ang - 1.2) * 1.4
        b_sw = math.sin(ang + 0.5) * 0.9

        # 1. Slender Tapered Ribbon Tail & Body (x=3..50, y=9..13)
        body_pts = [
            (50.0, 9.2), (40.0, 9.5), (30.0, 9.8 + w1*0.3), (20.0, 10.0 + w1*0.6), (10.0, 10.2 + w2), (3.0, 10.5 + w2),
            (3.0, 11.5 + w2), (10.0, 11.8 + w2), (20.0, 11.8 + w1*0.6), (30.0, 11.8 + w1*0.3), (40.0, 12.0), (50.0, 12.0)
        ]
        P.append(part(body_pts, drag_md, z=1.0, name='serpentine_body', shade='dome', tone=3, lightp=(0.60, 0.30)))

        # Delicate dorsal and anal fin ribbons
        P.append(line([(6.0, 9.5 + w2), (36.0, 9.5)], drag_lt[2], z=0.75, w=0.35))
        P.append(line([(10.0, 12.0 + w1), (36.0, 12.0)], drag_lt[2], z=0.75, w=0.35))

        # Lateral photophore row (turquoise dots)
        for px in range(16, 48, 3):
            P.append(part(ell(px, 12.0, 0.4, 0.4), lure_glow, z=1.1, shade='flat', tone=5))

        # 2. Cranium & Head (x=50..58, y=7..13)
        cranium_pts = [
            (50.0, 9.2), (53.0, 7.8), (56.5, 8.0), (58.5, 9.2),
            (57.5, 10.8), (53.0, 10.8), (50.0, 10.5)
        ]
        P.append(part(cranium_pts, drag_md, z=1.2, name='cranium', shade='dome', tone=3))

        eyes = [(54.5, 8.8, '#ffffff'), (55.0, 8.8, '#06060c')]

        # 3. Slender Mandible
        mandible_pts = [(50.0, 10.8), (54.5, 12.5), (59.0, 10.8)]
        P.append(part(cap(mandible_pts, [0.7, 0.6, 0.5]), drag_lt, z=1.3, name='mandible', shade='flat', tone=4))

        # Translucent needle fangs
        P.append(line([(58.0, 10.5), (57.5, 8.2)], '#ffffff', z=1.5, w=0.35))
        P.append(line([(55.5, 11.8), (55.0, 9.5)], '#ffffff', z=1.5, w=0.35))

        # 4. CHIN BARBEL WITH LUMINOUS BULB (trailing downward from chin)
        barbel_pts = [
            (54.5, 12.2),
            (53.0 + b_sw*0.4, 15.0),
            (50.0 + b_sw*0.8, 17.2),
            (46.0 + b_sw*1.1, 18.2)
        ]
        P.append(part(cap(barbel_pts, [0.45, 0.35, 0.3, 0.3]), barbel_col, z=1.4, name='chin_barbel', shade='flat', tone=4))

        bx, by = 46.0 + b_sw*1.1, 18.2
        P.append(part(ell(bx, by, 1.4, 0.9, 15), lure_pink, z=1.5, name='barbel_bulb', shade='flat', tone=5))
        P.append(part(ell(bx - 0.4, by, 0.5, 0.5), lure_glow, z=1.55, name='barbel_core', shade='flat', tone=5))

        return P, eyes

    return PartSwimmer('idiacanthus_antrostomus', frame, CW, CH, tilt=6.0)

# =============================================================================
# SCENE CONFIGURATION FOR SEEP3 SPECIES
# =============================================================================
SCENE = {
    # 6 Crawlers (benthic)
    'giant_isopod': {'speed': 4, 'fps': 5, 'move_prefix': 'crawl_', 'bob_amount': 0.0, 'move_time': (2, 5), 'idle_time': (3, 7), 'crowd_radius': (45, 8)},
    'yeti_crab': {'speed': 3, 'fps': 5, 'move_prefix': 'crawl_', 'bob_amount': 0.0, 'move_time': (2, 4), 'idle_time': (3, 8), 'crowd_radius': (35, 8)},
    'swimming_sea_cucumber': {'speed': 3, 'fps': 5, 'move_prefix': 'crawl_', 'bob_amount': 0.0, 'move_time': (3, 6), 'idle_time': (2, 6), 'crowd_radius': (40, 8)},
    'giant_sea_spider': {'speed': 3, 'fps': 4, 'move_prefix': 'crawl_', 'bob_amount': 0.0, 'move_time': (3, 7), 'idle_time': (3, 8), 'crowd_radius': (40, 8)},
    'venus_flytrap_anemone': {'speed': 0, 'fps': 4, 'move_prefix': 'crawl_', 'bob_amount': 0.0, 'move_time': (1, 2), 'idle_time': (5, 12), 'crowd_radius': (30, 8)},
    'giant_chemosynthetic_clam': {'speed': 0, 'fps': 4, 'move_prefix': 'crawl_', 'bob_amount': 0.0, 'move_time': (1, 2), 'idle_time': (6, 14), 'crowd_radius': (25, 8)},

    # 9 Swimmers (bathypelagic)
    'dumbo_octopus': {'band': (90, 260), 'speed': 14, 'fps': 7, 'crowd': 40, 'rest': (1.5, 4.0)},
    'macropinna_microstoma': {'band': (110, 270), 'speed': 12, 'fps': 7, 'crowd': 35, 'rest': (2.0, 5.0)},
    'tiburonia_granrojo': {'band': (70, 250), 'speed': 10, 'fps': 6, 'crowd': 45, 'rest': (1.0, 3.0)},
    'cranchia_scabra': {'band': (90, 270), 'speed': 15, 'fps': 8, 'crowd': 35, 'rest': (1.5, 4.0)},
    'histioteuthis_bonnellii': {'band': (100, 280), 'speed': 16, 'fps': 8, 'crowd': 40, 'rest': (1.0, 3.5)},
    'eurypharynx_pelecanoides': {'band': (80, 260), 'speed': 14, 'fps': 8, 'crowd': 45, 'rest': (1.0, 3.5)},
    'anoplogaster_cornuta': {'band': (90, 270), 'speed': 18, 'fps': 8, 'crowd': 40, 'rest': (1.0, 3.0)},
    'chauliodus_sloani': {'band': (100, 290), 'speed': 16, 'fps': 8, 'crowd': 45, 'rest': (1.5, 4.0)},
    'idiacanthus_antrostomus': {'band': (100, 290), 'speed': 15, 'fps': 8, 'crowd': 40, 'rest': (1.5, 4.0)},
}
