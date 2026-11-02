"""Invertebrate swimmer generator (medusae, squids, pelagic octopods, swimming decapods).
Provides biological archetypes that do NOT use fish anatomy (no caudal fins, no dorsal fin rays,
no teleost peduncles). Each class produces a valid 6-direction spritesheet (E, SE, SW, W, NW, NE)
with 4-frame animation (A-B-A-C) and native .sheet() method compatible with build.py and creature_audit.py.
"""
import math, numpy as np
from PIL import Image
from scipy.ndimage import rotate
import pal

ROWS = [('E', 1, 0), ('SE', 1, -1), ('SW', -1, -1), ('W', -1, 0), ('NW', 1, -1), ('NE', 1, 1)]

def rot_sprite(img_rgba, angle_deg):
    """Rotate image by angle using nearest-neighbor / clean interpolation."""
    if angle_deg == 0:
        return img_rgba.copy()
    im = Image.fromarray(img_rgba, 'RGBA')
    rotated = im.rotate(angle_deg, resample=Image.NEAREST, expand=False)
    return np.array(rotated)

# =============================================================================
# 1. JELLYFISH (Medusa)
# Umbrella bell + oral arms + marginal tentacles, pulsing jet propulsion.
# =============================================================================
class Jellyfish:
    def __init__(self, name, bell_w, bell_h, arm_len, colors, tilt=4):
        """
        bell_w, bell_h: dimensions of the bell dome (half-width, height).
        arm_len: length of oral arms trailing behind.
        colors: dict with keys 'dome_deep', 'dome_mid', 'dome_lit', 'rim', 'arms'
        """
        self.name = name
        self.bw = bell_w
        self.bh = bell_h
        self.arm_len = arm_len
        self.colors = colors
        self.tilt = tilt

    def draw_frame(self, phase):
        # Canvas for single direction (E-facing: dome facing right, arms trailing left)
        # Total length: arm_len + bell_h + margin
        w_pad = 6
        h_pad = 6
        total_w = self.arm_len + self.bh + w_pad * 2
        total_h = self.bw * 2 + h_pad * 2
        img = np.zeros((total_h, total_w, 4), dtype=np.uint8)

        cx = w_pad + self.arm_len + self.bh // 2
        cy = total_h // 2

        # Pulsing cycle: phase in (-1, 0, 1, 0)
        # Contraction: bell narrows, elongates slightly, arms stream straight
        # Relaxation: bell widens, arms flare
        dr_w = -1 if phase == 1 else (1 if phase == -1 else 0)
        eff_bw = self.bw + dr_w
        eff_bh = self.bh - dr_w // 2

        # 1. Draw oral arms (fleshy trailing lobes from subumbrella)
        arm_c = np.array(pal.h2r(self.colors.get('arms', '#8a1624')) * 255)
        rim_c = np.array(pal.h2r(self.colors.get('rim', '#d6384a')) * 255)
        dome_mid = np.array(pal.h2r(self.colors.get('dome_mid', '#6a121e')) * 255)
        dome_lit = np.array(pal.h2r(self.colors.get('dome_lit', '#a42030')) * 255)
        dome_deep = np.array(pal.h2r(self.colors.get('dome_deep', '#2e0a12')) * 255)

        base_x = cx - eff_bh // 2
        for arm_idx, y_off in enumerate([-eff_bw * 0.45, -eff_bw * 0.15, eff_bw * 0.15, eff_bw * 0.45]):
            wave = math.sin(phase * 1.2 + arm_idx * 1.5) * 1.8
            for x_rel in range(self.arm_len):
                x = int(base_x - x_rel)
                if x < 0 or x >= total_w: continue
                # taper thickness
                th = max(1, int(3.0 * (1.0 - x_rel / self.arm_len)))
                y_center = int(cy + y_off * (1.0 - 0.4 * x_rel / self.arm_len) + wave * (x_rel / self.arm_len))
                for dy in range(-th // 2, th // 2 + 1):
                    y = y_center + dy
                    if 0 <= y < total_h:
                        alpha = int(240 * (1.0 - 0.3 * (x_rel / self.arm_len)))
                        img[y, x] = [*arm_c, alpha]

        # 2. Draw umbrella dome (bell)
        # Parabolic/elliptical dome from base_x to base_x + eff_bh
        for y in range(total_h):
            dy = (y - cy) / max(1, eff_bw)
            if abs(dy) > 1.0: continue
            # Depth along x
            depth_span = eff_bh * math.sqrt(max(0, 1.0 - dy ** 2))
            x_min = base_x
            x_max = int(base_x + depth_span)
            for x in range(x_min, x_max + 1):
                if 0 <= x < total_w:
                    # 2D volume shading: light from above (y < cy) and right (x > base_x)
                    x_norm = (x - base_x) / max(1, eff_bh)
                    y_norm = (cy - y) / max(1, eff_bw)  # positive up
                    if x_norm > 0.8:
                        c = dome_lit
                    elif y_norm > 0.2:
                        c = dome_mid
                    elif y_norm < -0.3:
                        c = dome_deep
                    else:
                        c = dome_mid
                    # Margin rim highlight
                    if x == x_max or abs(dy) > 0.92:
                        c = rim_c
                    img[y, x] = [*c, 255]

        return img

    def sheet(self):
        # 4 frames: A, B, A, C (phases: 0, 1, 0, -1)
        phases = [0, 1, 0, -1]
        raw_frames = [self.draw_frame(p) for p in phases]

        # Determine tight bounding box across all frames
        min_x, min_y, max_x, max_y = 999, 999, -1, -1
        for f in raw_frames:
            vis = np.argwhere(f[:, :, 3] > 0)
            if len(vis) > 0:
                y0, x0 = vis.min(axis=0)[:2]
                y1, x1 = vis.max(axis=0)[:2]
                min_x = min(min_x, x0); min_y = min(min_y, y0)
                max_x = max(max_x, x1); max_y = max(max_y, y1)

        W = max_x - min_x + 1 + 4  # safety padding
        H = max_y - min_y + 1 + 4
        # Make W, H even
        W += W % 2; H += H % 2

        # Crop & center base frames
        base_frames = []
        for f in raw_frames:
            canvas = np.zeros((H, W, 4), dtype=np.uint8)
            cropped = f[min_y:max_y + 1, min_x:max_x + 1]
            ch, cw = cropped.shape[:2]
            ox = (W - cw) // 2
            oy = (H - ch) // 2
            canvas[oy:oy + ch, ox:ox + cw] = cropped
            base_frames.append(canvas)

        # Build 6 direction rows (E, SE, SW, W, NW, NE)
        # Tilt applied to SE/NE (tilt deg), SW/NW (mirror + tilt), W (mirror)
        sheet_rows = []
        for (rname, facing, td) in ROWS:
            ang = self.tilt * td
            row_frames = []
            for fr in base_frames:
                f_cur = fr.copy()
                if facing == -1:
                    f_cur = np.fliplr(f_cur)
                if ang != 0:
                    f_cur = rot_sprite(f_cur, ang * facing)
                row_frames.append(f_cur)
            sheet_rows.append(np.concatenate(row_frames, axis=1))

        full_sheet = np.concatenate(sheet_rows, axis=0)
        tags = [(r[0], idx * 4, idx * 4 + 3) for idx, r in enumerate(ROWS)]
        return full_sheet, W, H, tags

# =============================================================================
# 2. SQUID (Teuthida)
# Torpedo/cone mantle, muscular apex fins, distinct neck, trailing arm cluster.
# Mantle leads (backward swimmer = mantle apex faces forward).
# =============================================================================
class Squid:
    def __init__(self, name, mantle_len, mantle_depth, arm_len, colors, tilt=10):
        self.name = name
        self.ml = mantle_len
        self.md = mantle_depth
        self.arm_len = arm_len
        self.colors = colors
        self.tilt = tilt

    def draw_frame(self, phase):
        # E-facing: mantle apex leads on right, tentacles trail on left
        w_pad, h_pad = 6, 6
        total_w = self.arm_len + self.ml + w_pad * 2
        total_h = self.md * 2 + h_pad * 2
        img = np.zeros((total_h, total_w, 4), dtype=np.uint8)

        cx = w_pad + self.arm_len + self.ml // 2
        cy = total_h // 2

        # Color palette
        c_mantle = np.array(pal.h2r(self.colors.get('mantle', '#6e1640')) * 255)
        c_lit = np.array(pal.h2r(self.colors.get('lit', '#ac2464')) * 255)
        c_dark = np.array(pal.h2r(self.colors.get('dark', '#320c20')) * 255)
        c_fin = np.array(pal.h2r(self.colors.get('fin', '#961e54')) * 255)
        c_arms = np.array(pal.h2r(self.colors.get('arms', '#84184a')) * 255)
        c_eye = np.array(pal.h2r(self.colors.get('eye_glow', '#2ee066')) * 255)

        base_x = cx - self.ml // 2
        apex_x = base_x + self.ml

        # 1. Trailing tentacles / arms (undulating leftward from base_x)
        for arm_i, y_pos in enumerate([-self.md * 0.4, -self.md * 0.15, self.md * 0.15, self.md * 0.4]):
            wave = math.sin(phase * 1.5 + arm_i * 1.2) * 1.5
            for x_rel in range(self.arm_len):
                x = int(base_x - x_rel)
                if x < 0 or x >= total_w: continue
                th = max(1, int(2.5 * (1.0 - x_rel / self.arm_len)))
                y_center = int(cy + y_pos * (1.0 - 0.3 * x_rel / self.arm_len) + wave * (x_rel / self.arm_len))
                for dy in range(-th // 2, th // 2 + 1):
                    y = y_center + dy
                    if 0 <= y < total_h:
                        img[y, x] = [*c_arms, 240]

        # 2. Eye at head (near base_x + 3)
        eye_x = base_x + 3
        eye_y = cy - int(self.md * 0.2)

        # 3. Mantle cone
        for x in range(base_x, apex_x + 1):
            if x < 0 or x >= total_w: continue
            u = (x - base_x) / max(1, self.ml)  # 0 at head, 1 at apex
            # Torpedo/cone depth
            d = self.md * math.sin(math.pi * u) ** 0.55 if u < 0.9 else self.md * (1.0 - u) * 4.0
            y_min = int(cy - d)
            y_max = int(cy + d)
            for y in range(y_min, y_max + 1):
                if 0 <= y < total_h:
                    y_rel = (cy - y) / max(1, self.md)
                    if y_rel > 0.3: c = c_lit
                    elif y_rel < -0.3: c = c_dark
                    else: c = c_mantle
                    img[y, x] = [*c, 255]

        # 4. Apex muscular fins (flaps on sides of mantle near apex)
        fin_start = int(apex_x - self.ml * 0.35)
        for x in range(fin_start, apex_x + 1):
            fu = (x - fin_start) / max(1, (apex_x - fin_start))
            fin_span = int(self.md * 0.75 * math.sin(math.pi * fu))
            for y in [cy - int(self.md * 0.6) - fin_span, cy + int(self.md * 0.6) + fin_span]:
                for dy in range(-1, 2):
                    yy = y + dy
                    if 0 <= yy < total_h and 0 <= x < total_w:
                        img[yy, x] = [*c_fin, 230]

        # 5. Glowing eye
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                if 0 <= eye_y + dy < total_h and 0 <= eye_x + dx < total_w:
                    img[eye_y + dy, eye_x + dx] = [*c_eye, 255]
        # 1px dark pupil
        if 0 <= eye_y < total_h and 0 <= eye_x < total_w:
            img[eye_y, eye_x] = [12, 18, 20, 255]

        return img

    def sheet(self):
        phases = [0, 1, 0, -1]
        raw_frames = [self.draw_frame(p) for p in phases]
        min_x, min_y, max_x, max_y = 999, 999, -1, -1
        for f in raw_frames:
            vis = np.argwhere(f[:, :, 3] > 0)
            if len(vis) > 0:
                y0, x0 = vis.min(axis=0)[:2]
                y1, x1 = vis.max(axis=0)[:2]
                min_x = min(min_x, x0); min_y = min(min_y, y0)
                max_x = max(max_x, x1); max_y = max(max_y, y1)

        W = max_x - min_x + 1 + 4
        H = max_y - min_y + 1 + 4
        W += W % 2; H += H % 2

        base_frames = []
        for f in raw_frames:
            canvas = np.zeros((H, W, 4), dtype=np.uint8)
            cropped = f[min_y:max_y + 1, min_x:max_x + 1]
            ch, cw = cropped.shape[:2]
            ox = (W - cw) // 2
            oy = (H - ch) // 2
            canvas[oy:oy + ch, ox:ox + cw] = cropped
            base_frames.append(canvas)

        sheet_rows = []
        for (rname, facing, td) in ROWS:
            ang = self.tilt * td
            row_frames = []
            for fr in base_frames:
                f_cur = fr.copy()
                if facing == -1:
                    f_cur = np.fliplr(f_cur)
                if ang != 0:
                    f_cur = rot_sprite(f_cur, ang * facing)
                row_frames.append(f_cur)
            sheet_rows.append(np.concatenate(row_frames, axis=1))

        full_sheet = np.concatenate(sheet_rows, axis=0)
        tags = [(r[0], idx * 4, idx * 4 + 3) for idx, r in enumerate(ROWS)]
        return full_sheet, W, H, tags

# =============================================================================
# 3. SWIMMING PRAWN / DECAPOD (Decapoda)
# Carapace with rostrum, 6 segmented abdominal somites, caridean hump,
# fan uropods + telson, beating swimming pleopods underneath.
# =============================================================================
class SwimmingPrawn:
    def __init__(self, name, body_len, body_depth, colors, tilt=10):
        self.name = name
        self.bl = body_len
        self.bd = body_depth
        self.colors = colors
        self.tilt = tilt

    def draw_frame(self, phase):
        # E-facing: rostrum/head on right, uropod tail fan on left
        w_pad, h_pad = 6, 6
        total_w = self.bl + w_pad * 2 + 10  # extra room for antennae
        total_h = self.bd * 2 + h_pad * 2 + 8  # room for pleopods
        img = np.zeros((total_h, total_w, 4), dtype=np.uint8)

        cx = total_w // 2 - 2
        cy = total_h // 2 - 2

        c_carapace = np.array(pal.h2r(self.colors.get('carapace', '#a01828')) * 255)
        c_lit = np.array(pal.h2r(self.colors.get('lit', '#e03448')) * 255)
        c_dark = np.array(pal.h2r(self.colors.get('dark', '#500814')) * 255)
        c_pleopod = np.array(pal.h2r(self.colors.get('pleopod', '#c82438')) * 255)
        c_uropod = np.array(pal.h2r(self.colors.get('uropod', '#b02030')) * 255)

        base_x = cx - self.bl // 2
        head_x = base_x + self.bl

        # 1. Beating pleopods (under abdomen: x = base_x + 4 .. base_x + 18)
        # Metachronal wave stroke across phases
        for p_idx, px_off in enumerate([5, 9, 13, 17]):
            p_x = base_x + px_off
            stroke = math.sin(phase * 1.5 - p_idx * 0.8) * 2.0
            p_len = 4
            for dy in range(p_len):
                yy = cy + int(self.bd * 0.45) + dy
                xx = int(p_x - dy * 0.5 + stroke)
                if 0 <= yy < total_h and 0 <= xx < total_w:
                    img[yy, xx] = [*c_pleopod, 230]

        # 2. Segmented abdomen and carapace
        # Segment 3 (hump) at x = base_x + self.bl * 0.45
        for x in range(base_x, head_x + 1):
            if x < 0 or x >= total_w: continue
            u = (x - base_x) / max(1, self.bl)
            # Caridean hump profile: high arch at u = 0.45
            if u < 0.6:
                # Abdomen
                hump = math.sin(math.pi * u / 0.6) * 1.8
                d_top = self.bd * 0.5 + hump
                d_bot = self.bd * 0.4
            else:
                # Cephalothorax
                d_top = self.bd * 0.45
                d_bot = self.bd * 0.55

            y_min = int(cy - d_top)
            y_max = int(cy + d_bot)
            for y in range(y_min, y_max + 1):
                if 0 <= y < total_h:
                    y_rel = (cy - y) / max(1, self.bd)
                    # Segmentation lines (dark vertical grooves)
                    is_groove = any(abs(x - int(base_x + self.bl * k)) <= 0 for k in [0.15, 0.30, 0.45, 0.60])
                    if is_groove:
                        c = c_dark
                    elif y_rel > 0.2:
                        c = c_lit
                    elif y_rel < -0.2:
                        c = c_dark
                    else:
                        c = c_carapace
                    img[y, x] = [*c, 255]

        # 3. Uropod tail fan + telson (at base_x)
        for dy in range(-4, 5):
            yy = cy + dy
            for dx in range(-5, 1):
                xx = base_x + dx
                if 0 <= yy < total_h and 0 <= xx < total_w:
                    if abs(dy) <= abs(dx) + 1:
                        img[yy, xx] = [*c_uropod, 240]

        # 4. Rostrum & Antennae (at head_x)
        # Pointed serrated rostrum
        for rx in range(1, 6):
            xx = head_x + rx
            yy = cy - int(self.bd * 0.2)
            if 0 <= yy < total_h and 0 <= xx < total_w:
                img[yy, xx] = [*c_lit, 255]
        # Long antenna sweeping back over dorsal
        for ax in range(1, 14):
            xx = head_x + 2 - ax
            yy = cy - int(self.bd * 0.5) - int(ax * 0.35)
            if 0 <= yy < total_h and 0 <= xx < total_w:
                img[yy, xx] = [*c_lit, 220]

        # 5. Eye on short stalk
        eye_x = head_x - 3
        eye_y = cy - int(self.bd * 0.3)
        if 0 <= eye_y < total_h and 0 <= eye_x < total_w:
            img[eye_y, eye_x] = [20, 20, 24, 255]
            img[eye_y - 1, eye_x] = [240, 220, 180, 255]

        return img

    def sheet(self):
        phases = [0, 1, 0, -1]
        raw_frames = [self.draw_frame(p) for p in phases]
        min_x, min_y, max_x, max_y = 999, 999, -1, -1
        for f in raw_frames:
            vis = np.argwhere(f[:, :, 3] > 0)
            if len(vis) > 0:
                y0, x0 = vis.min(axis=0)[:2]
                y1, x1 = vis.max(axis=0)[:2]
                min_x = min(min_x, x0); min_y = min(min_y, y0)
                max_x = max(max_x, x1); max_y = max(max_y, y1)

        W = max_x - min_x + 1 + 4
        H = max_y - min_y + 1 + 4
        W += W % 2; H += H % 2

        base_frames = []
        for f in raw_frames:
            canvas = np.zeros((H, W, 4), dtype=np.uint8)
            cropped = f[min_y:max_y + 1, min_x:max_x + 1]
            ch, cw = cropped.shape[:2]
            ox = (W - cw) // 2
            oy = (H - ch) // 2
            canvas[oy:oy + ch, ox:ox + cw] = cropped
            base_frames.append(canvas)

        sheet_rows = []
        for (rname, facing, td) in ROWS:
            ang = self.tilt * td
            row_frames = []
            for fr in base_frames:
                f_cur = fr.copy()
                if facing == -1:
                    f_cur = np.fliplr(f_cur)
                if ang != 0:
                    f_cur = rot_sprite(f_cur, ang * facing)
                row_frames.append(f_cur)
            sheet_rows.append(np.concatenate(row_frames, axis=1))

        full_sheet = np.concatenate(sheet_rows, axis=0)
        tags = [(r[0], idx * 4, idx * 4 + 3) for idx, r in enumerate(ROWS)]
        return full_sheet, W, H, tags
