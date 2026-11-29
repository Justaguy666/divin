"""Install the 29 Nov 2026 patch round (all approved by Khoi, boards in Claude outputs/pipeline_study/round/):
  fin audit   finfix/ (43 adipose + glass bloodfin dorsal), finfix_A (anal fins), finfix_B (no pelvics / pectoral moved),
              finfix_C (missing dorsals), finfix_D (separate dorsals), finfix_EF (joined dorsals, chili caudal),
              finfix_E2 (long dorsals + seaperch hole) - same file names, replaced in place
  #58         patch_rr_fins (rr fin contrast x0.70): minnow, golden spined loach, gudgeon, mediterranean barbel, schraetzer, streber
              (dace and bleak are rebuilt by #60 and need no patch)
  #59         rule-violating species out, own species in:  rr gammarus -> freshwater blenny, rr mayfly nymph -> round goby,
              rr stonefly nymph -> zander, rr pearl mussel -> balkan terrapin, mr silver arowana (also in bw) -> payara,
              mr chinese pond mussel -> out (its replacement, the mitten crab, is HELD: the same species as ms_eriocheir_sinensis)
  #60         rr asp / chub / dace / danube roach / nase / bleak rebuilt (remake_v3_rr8)
  #61         mr giants to <= 64 px (remake_v3_mr9, arapaima stays the 72 px showpiece), softer scale lattices;
              ap false gharial and rl emperor cichlid to 64 px (remake_v3_wide1)
  #62         kp natives clean pass (kp_natives_clean; the dojo on top of its group C dorsal)
Old sheets, their .png.import and .aseprite, and the removed species' scenes go to _to_delete/ (no rm).  Scenes of renamed sheets
get the new path and frame_size; the aquarium scenes swap the removed species for the new ones at the same place.
Writes batches/patch_2911_aseprite.lua listing every sheet to rebuild.  usage: python install_patch_2911.py"""
import os, re, glob, shutil
HD = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); ROOT = os.path.abspath(os.path.join(HD, '..', '..', '..'))
OUT = os.path.join(HD, '_out'); RND = os.path.join(ROOT, 'Claude outputs', 'pipeline_study', 'round')
TD = os.path.join(ROOT, '_to_delete', 'patch_2911'); os.makedirs(TD, exist_ok=True)
A = os.path.join(ROOT, 'assets', 'creatures'); S = os.path.join(ROOT, 'scenes', 'creatures')


def asset_of(sheet):
    g = glob.glob(os.path.join(A, '*', '*', sheet)); return g[0] if g else None
def dir_of_prefix(pre):
    return os.path.dirname(glob.glob(os.path.join(A, '*', '*', pre + '_*_4f.png'))[0])
def stash(path):
    if path and os.path.exists(path):
        rel = os.path.relpath(path, ROOT); dst = os.path.join(TD, rel); os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.move(path, dst)


written = {}                                                   # dest sheet name -> source file
def put(src, name=None):
    name = name or os.path.basename(src); assert name not in written, 'two patches for ' + name; written[name] = src

# 1. same-name replacements
for d in ('finfix', 'finfix_A', 'finfix_B', 'finfix_D', 'finfix_EF'):
    for f in sorted(glob.glob(os.path.join(OUT, d, '*_4f.png'))):
        if d == 'finfix_EF' and 'swallowtail_seaperch' in f: continue          # the E2 copy is the newer one
        put(f)
for f in sorted(glob.glob(os.path.join(OUT, 'finfix_C', '*_4f.png'))):
    if 'kp_dojo_loach' not in f: put(f)                                         # the dojo comes from kp_clean (built on top)
for f in sorted(glob.glob(os.path.join(OUT, 'finfix_E2', '*_4f.png'))): put(f)
for f in sorted(glob.glob(os.path.join(OUT, 'kp_clean', '*_4f.png'))): put(f)
for n in ('eurasian_minnow', 'golden_spined_loach', 'gudgeon', 'mediterranean_barbel', 'schraetzer', 'streber'):
    put(glob.glob(os.path.join(RND, 'patch_rr_fins', 'rr_%s_*_4f.png' % n))[0])
for n in ('asp_swim_60x24', 'chub_swim_50x22', 'dace_swim_42x18', 'danube_roach_swim_48x22', 'nase_swim_50x20', 'bleak_swim_42x14'):
    put(os.path.join(OUT, 'rr_%s_4f.png' % n))
for n in ('mr_grass_carp_swim_56x20', 'mr_bighead_carp_swim_56x24', 'mr_arapaima_swim_72x24'): put(os.path.join(OUT, n + '_4f.png'))
# 2. renamed (size changed)
RENAMED = {'mr_mekong_giant_catfish_swim_72x28_4f.png': 'mr_mekong_giant_catfish_swim_64x25_4f.png',
           'mr_giant_barb_swim_72x36_4f.png': 'mr_giant_barb_swim_64x32_4f.png',
           'mr_giant_snakehead_swim_66x20_4f.png': 'mr_giant_snakehead_swim_64x20_4f.png',
           'mr_wallago_swim_70x20_4f.png': 'mr_wallago_swim_64x20_4f.png',
           'mr_chinese_sturgeon_swim_72x20_4f.png': 'mr_chinese_sturgeon_swim_64x18_4f.png',
           'ap_false_gharial_move_72x14_4f.png': 'ap_false_gharial_move_64x14_4f.png',
           'rl_emperor_cichlid_swim_72x28_4f.png': 'rl_emperor_cichlid_swim_64x25_4f.png'}
for old, new in RENAMED.items(): put(os.path.join(OUT, new))
# 3. new species and their templates (scene fields copied from a species of the same niche)
NEW = {'rr_freshwater_blenny_swim_40x14_4f.png': ('rr_gammarus', 'rr_streber', (0, None)),
       'rr_round_goby_swim_40x16_4f.png': ('rr_mayfly_nymph', 'rr_gudgeon', (0, None)),
       'rr_zander_swim_56x16_4f.png': ('rr_stonefly_nymph', 'rr_asp', (0, 120.0)),
       'rr_balkan_terrapin_move_40x16_4f.png': ('rr_pearl_mussel', 'kp_japanese_pond_turtle', (0, None)),
       'mr_payara_swim_62x22_4f.png': ('mr_silver_arowana', 'mr_silver_arowana', (0, None))}
REMOVED_ONLY = ['mr_chinese_pond_mussel']
for n in NEW: put(os.path.join(OUT, n))
for k, v in written.items(): assert os.path.exists(v), v


def wfile(path, text):
    for k in range(6):                                                           # the mounted Windows folder sometimes refuses once
        try: open(path, 'w', newline='\n').write(text); return
        except OSError:
            import time; time.sleep(0.6)
    raise OSError('cannot write ' + path)


def camel(n): return ''.join(w.capitalize() for w in n.split('_'))
def scene_path(n): return glob.glob(os.path.join(S, '*', '*', n + '.tscn'))[0]


def main():
    changed = []
    for name, src in sorted(written.items()):
        pre = name[:2]; dest_dir = dir_of_prefix(pre); dest = os.path.join(dest_dir, name)
        for k in range(5):                                                       # the mounted Windows folder sometimes refuses once
            try: shutil.copyfile(src, dest); break
            except OSError:
                import time; time.sleep(0.5)
        else: raise OSError('cannot write ' + dest)
        changed.append(dest)
    for old, new in RENAMED.items():                                             # old sheet + import + aseprite out, scene updated
        p = asset_of(old); stash(p); stash(p + '.import')
        n = re.match(r'(.+)_(swim|move)_', old)[1]; stash(os.path.join(os.path.dirname(p), n + '.aseprite'))
        sp = scene_path(n); s = open(sp).read(); w, h = re.search(r'_(\d+)x(\d+)_4f', new).groups()
        s = s.replace(old, new); s = re.sub(r'frame_size = Vector2i\(\d+, \d+\)', 'frame_size = Vector2i(%s, %s)' % (w, h), s)
        wfile(sp, s)
    finish(changed)


def finish(changed):
    aq_edits = {}
    for sheet, (gone, tmpl, _) in NEW.items():
        n = re.match(r'(.+)_(swim|move)_', sheet)[1]; w, h = re.search(r'_(\d+)x(\d+)_4f', sheet).groups()
        out = os.path.join(S, 'freshwater', {'rr': 'rocky_river', 'mr': 'muddy_river'}[sheet[:2]], n + '.tscn')
        aq_edits.setdefault(sheet[:2], []).append((gone, n))
        if os.path.exists(out): continue
        t = open(scene_path(tmpl)).read(); tsheet = re.search(r'path="(res://assets/[^"]+)"', t)[1]
        t = t.replace(tsheet, 'res://' + os.path.relpath(os.path.join(dir_of_prefix(sheet[:2]), sheet), ROOT).replace(os.sep, '/'))
        t = re.sub(r'\[node name="\w+"', '[node name="%s"' % camel(n), t, 1)
        t = re.sub(r'frame_size = Vector2i\(\d+, \d+\)', 'frame_size = Vector2i(%s, %s)' % (w, h), t)
        wfile(out, t)
    for gone in [g for g, _, _ in NEW.values()] + REMOVED_ONLY:
        g = glob.glob(os.path.join(A, '*', '*', gone + '_*_4f.png'))
        if g: p = g[0]; stash(p); stash(p + '.import'); stash(os.path.join(os.path.dirname(p), gone + '.aseprite'))
        g = glob.glob(os.path.join(S, '*', '*', gone + '.tscn'))
        if g: stash(g[0])
    for g in REMOVED_ONLY: aq_edits.setdefault(g[:2], []).append((g, None))
    for pre, edits in aq_edits.items():                                           # aquarium: swap at the same place, or drop
        ap = os.path.join(ROOT, 'scenes', 'aquarium', pre + '_aquarium.tscn'); s = open(ap).read()
        for gone, n in edits:
            m = re.search(r'\[ext_resource type="PackedScene" path="([^"]*/%s\.tscn)" id="([^"]+)"\]\n' % gone, s)
            if n:
                s = s.replace(m[1], m[1].replace(gone + '.tscn', n + '.tscn'))
                s = s.replace('[node name="%s"' % camel(gone), '[node name="%s"' % camel(n))
            else:
                s = s.replace(m[0], '')
                s = re.sub(r'\n\[node name="%s\d*" parent="Creatures"[^\n]*\nposition = [^\n]*\n' % camel(gone), '\n', s)
        wfile(ap, s)
    # Aseprite rebuild list
    L = []
    for p in sorted(changed):
        name = os.path.basename(p); m = re.match(r'(.+)_(swim|move)_(\d+)x(\d+)_4f\.png', name)
        from PIL import Image
        rows = Image.open(p).height // int(m[4])
        L.append("{'%s','%s','%s',%s,%s,%d}" % (os.path.dirname(p).replace(ROOT, 'E:\\\\GameDev\\\\Games\\\\Godot\\\\divin').replace('/', '\\\\') + '\\\\', m[1], m[2], m[3], m[4], rows))
    lua = open(os.path.join(HD, 'batches', 'kp_aseprite.lua')).read()
    i = lua.index('local D ='); j = lua.index('local total = 0')
    body = lua[j:].replace("local name, kind, w, h, rows = e[1], e[2], e[3], e[4], e[5]", "local D, name, kind, w, h, rows = e[1], e[2], e[3], e[4], e[5], e[6]")
    body = body.replace("D .. PRE .. name .. '_'", "D .. name .. '_'").replace("D .. PRE .. name .. '.aseprite'", "D .. name .. '.aseprite'")
    head = '-- Rebuild the .aseprite of every sheet written by install_patch_2911.py (generated).  Run with the Aseprite MCP run_lua_script.\nlocal L = {\n ' + ',\n '.join(L) + ' }\n'
    wfile(os.path.join(HD, 'batches', 'patch_2911_aseprite.lua'), head + body)
    print(len(changed), 'sheets written,', len(RENAMED), 'renamed,', len(NEW), 'new,', len(NEW) + len(REMOVED_ONLY), 'removed')


if __name__ == '__main__':
    import sys
    if '--finish' in sys.argv: finish([os.path.join(dir_of_prefix(n[:2]), n) for n in written])
    else: main()
