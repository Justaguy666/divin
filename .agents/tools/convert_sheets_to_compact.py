"""Batch convert creature spritesheets and aseprite files to compact layouts:
- Swimmers: from 6 rows (E, SE, SW, W, NW, NE) to 3 rows (E, SE, NE)
- Crawlers: from 4 rows (move_R, move_L, idle_R, idle_L) to 2 rows (move, idle)
CrabScurriers (3 rows: move, idle, wave) are preserved untouched.
"""
import os, sys, re, glob
from PIL import Image
import numpy as np

# Add creature_gen to sys.path for ase.py
GEN_DIR = os.path.join(os.path.dirname(__file__), 'creature_gen')
if GEN_DIR not in sys.path:
    sys.path.append(GEN_DIR)
import ase

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def convert_sheet(png_path, dry_run=False):
    m = re.search(r'_(\d+)x(\d+)_4f\.png$', png_path)
    if not m:
        return None, "Not a valid creature sheet filename"
    
    w, h = int(m.group(1)), int(m.group(2))
    base_name = os.path.basename(png_path)
    ase_path = os.path.splitext(png_path)[0]
    # Remove _swim_... or _move_... to find the base .aseprite name
    ase_candidate = re.sub(r'_(swim|move|crawl)_\d+x\d+_4f$', '', ase_path) + '.aseprite'
    if not os.path.exists(ase_candidate):
        # Check in same folder with exact creature name
        prefix_match = re.match(r'^([a-z0-9_]+)_(swim|move|crawl)', base_name)
        if prefix_match:
            cand = os.path.join(os.path.dirname(png_path), prefix_match.group(1) + '.aseprite')
            if os.path.exists(cand):
                ase_candidate = cand

    with Image.open(png_path) as im:
        sheet = np.array(im.convert('RGBA'))
    
    total_h = sheet.shape[0]
    total_w = sheet.shape[1]
    if total_h % h != 0:
        return None, f"Height {total_h} not divisible by frame height {h}"
    
    rows = total_h // h
    is_crawler = ('move' in base_name or 'crawl' in base_name)

    if not is_crawler:
        # Swimmer
        if rows == 3:
            return 'skipped', 'Already 3 rows'
        if rows != 6:
            return None, f"Unexpected swimmer row count: {rows}"
        # Rows: 0: E, 1: SE, 2: SW, 3: W, 4: NW, 5: NE
        # Target: E, SE, NE -> rows 0, 1, 5
        row_E = sheet[0 * h:1 * h, :]
        row_SE = sheet[1 * h:2 * h, :]
        row_NE = sheet[5 * h:6 * h, :]
        new_sheet = np.concatenate([row_E, row_SE, row_NE], axis=0)
        tags = ['E', 'SE', 'NE']
    else:
        # Crawler
        if rows == 2:
            return 'skipped', 'Already 2 rows'
        if rows == 3:
            return 'skipped', 'CrabScurrier 3 rows (move, idle, wave)'
        if rows != 4:
            return None, f"Unexpected crawler row count: {rows}"
        # Rows: 0: move_R, 1: move_L, 2: idle_R, 3: idle_L
        # Target: move, idle -> rows 0, 2
        row_move = sheet[0 * h:1 * h, :]
        row_idle = sheet[2 * h:3 * h, :]
        new_sheet = np.concatenate([row_move, row_idle], axis=0)
        tags = ['move', 'idle']
    
    if not dry_run:
        # Save PNG
        Image.fromarray(new_sheet, 'RGBA').save(png_path)
        # Save .aseprite if exists
        if os.path.exists(ase_candidate):
            ase.write(ase_candidate, new_sheet, w, h, tags)
    
    return 'converted', f"{rows} -> {len(tags)} rows"

def process_directory(biome_dir, dry_run=False):
    target_dir = os.path.join(ROOT, 'assets', 'creatures', biome_dir) if not os.path.isabs(biome_dir) else biome_dir
    png_files = sorted(glob.glob(os.path.join(target_dir, '*_4f.png')))
    results = {'converted': 0, 'skipped': 0, 'errors': 0}
    for p in png_files:
        status, msg = convert_sheet(p, dry_run=dry_run)
        if status == 'converted':
            results['converted'] += 1
            print(f"  [OK] {os.path.basename(p)}: {msg}")
        elif status == 'skipped':
            results['skipped'] += 1
        else:
            results['errors'] += 1
            print(f"  [ERR] {os.path.basename(p)}: {msg}")
    return results

if __name__ == '__main__':
    target = sys.argv[1] if len(sys.argv) > 1 else 'all'
    dry_run = '--dry-run' in sys.argv
    if target == 'all':
        top = os.path.join(ROOT, 'assets', 'creatures')
        total = {'converted': 0, 'skipped': 0, 'errors': 0}
        for root, dirs, files in os.walk(top):
            pngs = [f for f in files if re.search(r'_\d+x\d+_4f\.png$', f)]
            if pngs:
                rel = os.path.relpath(root, top)
                print(f"\nProcessing {rel} ({len(pngs)} sheets)...")
                res = process_directory(root, dry_run=dry_run)
                for k in total:
                    total[k] += res[k]
        print(f"\nTotal: converted={total['converted']}, skipped={total['skipped']}, errors={total['errors']}")
    else:
        print(f"\nProcessing {target}...")
        res = process_directory(target, dry_run=dry_run)
        print(f"\nResult: {res}")
