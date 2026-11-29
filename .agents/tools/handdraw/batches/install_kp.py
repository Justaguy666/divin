"""Install the koi pond (kp_) creatures - 30 species approved by Khoi (28-29 Nov 2026).
 * 14 redrawn in round 3 (Oranda R3 benchmark) - their sheets come from Claude outputs/pipeline_study/round/<name>_r3 (r6 for the
   butterfly koi); the other 16 (wild carp + the 15 approved as they were) from the handdraw _out folder.  The pond mussel left the
   roster (no mussels in the game); the Japanese crayfish took its place.
 * writes assets/creatures/freshwater/koi_pond/kp_<name>_<kind>_<w>x<h>_4f.png, one scene per creature in
   scenes/creatures/freshwater/koi_pond/ (swimmer / crawler / crab_scurrier, parameters taken from a similar installed species),
   and the creature population of scenes/aquarium/kp_aquarium.tscn.  The .aseprite files are built afterwards with kp_aseprite.lua
   (Aseprite MCP); Godot writes the .png.import files when the editor opens the project.
usage: python install_kp.py"""
import os, re, random, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
HD = os.path.join(ROOT, '.agents', 'tools', 'handdraw', '_out')
R3 = os.path.join(ROOT, 'Claude outputs', 'pipeline_study', 'round')
ASSET = os.path.join(ROOT, 'assets', 'creatures', 'freshwater', 'koi_pond')
SCN = os.path.join(ROOT, 'scenes', 'creatures', 'freshwater', 'koi_pond')
AQ = os.path.join(ROOT, 'scenes', 'aquarium', 'kp_aquarium.tscn')
# name: (source, kind, w, h)
SRC = {
    'oranda': ('oranda_r3/oranda_r3_swim_48x32_4f.png', 'swim', 48, 32),
    'ryukin': ('ryukin_r3/ryukin_r3_swim_48x32_4f.png', 'swim', 48, 32),
    'ranchu': ('ranchu_r3/ranchu_r3_swim_48x32_4f.png', 'swim', 48, 32),
    'black_moor': ('black_moor_r3/black_moor_r3_swim_48x32_4f.png', 'swim', 48, 32),
    'pearlscale': ('pearlscale_r3/pearlscale_r3_swim_48x32_4f.png', 'swim', 48, 32),
    'butterfly_koi': ('butterfly_koi_r6/butterfly_koi_r6_swim_64x28_4f.png', 'swim', 64, 28),
    'shubunkin': ('shubunkin_r3/shubunkin_r3_swim_50x24_4f.png', 'swim', 50, 24),
    'kohaku': ('kohaku_r3/kohaku_r3_swim_56x24_4f.png', 'swim', 56, 24),
    'taisho_sanke': ('taisho_sanke_r3/taisho_sanke_r3_swim_56x24_4f.png', 'swim', 56, 24),
    'showa': ('showa_r3/showa_r3_swim_56x24_4f.png', 'swim', 56, 24),
    'yamabuki_ogon': ('yamabuki_ogon_r3/yamabuki_ogon_r3_swim_56x24_4f.png', 'swim', 56, 24),
    'asagi': ('asagi_r3/asagi_r3_swim_56x24_4f.png', 'swim', 56, 24),
    'comet_goldfish': ('comet_r3/comet_r3_swim_46x24_4f.png', 'swim', 46, 24),
    'japanese_crayfish': ('japanese_crayfish_r3/japanese_crayfish_r3_move_32x14_4f.png', 'move', 32, 14),
}
for n in ('wild_carp', 'dark_chub', 'dojo_loach', 'japanese_bitterling', 'japanese_catfish', 'japanese_dace', 'japanese_pond_turtle',
          'lake_prawn', 'mystery_snail', 'orange_medaka', 'rhinogobius', 'sawagani', 'semisulcospira', 'tamoroko',
          'white_spotted_char', 'yamame'):
    f = [x for x in os.listdir(HD) if re.match(r'kp_%s_(swim|move)_\d+x\d+_4f\.png$' % n, x)][0]
    k, w, h = re.match(r'kp_%s_(swim|move)_(\d+)x(\d+)_4f' % n, f).groups(); SRC[n] = ('@' + f, k, int(w), int(h))
# behaviour presets, each copied from an installed species of the same kind
SW = 'res://scenes/creatures/_shared/swimmer.tscn'; CR = 'res://scenes/creatures/_shared/crawler.tscn'
CB = 'res://scenes/creatures/_shared/crab_scurrier.tscn'
KOI = dict(rest_time='Vector2(1.5, 4.0)', crowd_radius='70.0', animation_fps='7.0', speed='12.0', area='Rect2(0, 60, 640, 170)')
FANCY = dict(rest_time='Vector2(1.5, 4.0)', crowd_radius='55.0', animation_fps='6.0', speed='7.0', area='Rect2(0, 50, 640, 170)')
SLIM = dict(rest_time='Vector2(1.0, 3.0)', crowd_radius='60.0', animation_fps='8.0', speed='13.0', area='Rect2(0, 40, 640, 170)')
RIVER = dict(rest_time='Vector2(0.8, 2.5)', crowd_radius='55.0', animation_fps='9.0', speed='18.0', area='Rect2(0, 30, 640, 170)')
P = {'wild_carp': KOI, 'kohaku': KOI, 'taisho_sanke': KOI, 'showa': KOI, 'yamabuki_ogon': KOI, 'asagi': KOI,
     'butterfly_koi': dict(KOI, speed='10.0', animation_fps='6.0'),
     'oranda': FANCY, 'ryukin': FANCY, 'ranchu': FANCY, 'black_moor': FANCY, 'pearlscale': dict(FANCY, speed='6.0'),
     'shubunkin': SLIM, 'comet_goldfish': SLIM,
     'dark_chub': RIVER, 'japanese_dace': RIVER, 'tamoroko': dict(RIVER, crowd_radius='45.0'), 'yamame': RIVER, 'white_spotted_char': RIVER,
     'japanese_bitterling': dict(rest_time='Vector2(1.0, 3.0)', crowd_radius='45.0', animation_fps='9.0', speed='14.0', area='Rect2(0, 80, 640, 150)'),
     'orange_medaka': dict(rest_time='Vector2(0.8, 2.5)', crowd_radius='35.0', animation_fps='10.0', speed='16.0', area='Rect2(0, 4, 640, 116)'),
     'japanese_catfish': dict(rest_time='Vector2(2.0, 6.0)', crowd_radius='70.0', animation_fps='6.0', speed='8.0', area='Rect2(0, 170, 640, 86)'),
     'rhinogobius': dict(rest_time='Vector2(1.5, 4.0)', crowd_radius='40.0', animation_fps='9.0', speed='10.0', area='Rect2(0, 190, 640, 66)'),
     'dojo_loach': dict(rest_time='Vector2(1.5, 4.0)', crowd_radius='50.0', animation_fps='8.0', speed='9.0', area='Rect2(0, 190, 640, 66)'),
     'japanese_pond_turtle': ('crawler', dict(bob_amount='0.5', move_time='Vector2(2, 5)', idle_time='Vector2(3, 8)', crowd_radius='Vector2(42, 8)', animation_fps='6.0', speed='5.0')),
     'lake_prawn': ('crawler', dict(bob_amount='0.0', move_time='Vector2(1, 3)', idle_time='Vector2(2, 5)', crowd_radius='Vector2(42, 8)', animation_fps='9.0', speed='8.0')),
     'mystery_snail': ('crawler', dict(bob_amount='0.0', move_time='Vector2(6, 10)', idle_time='Vector2(2, 6)', crowd_radius='Vector2(26, 8)', animation_fps='5.0', speed='2.0')),
     'semisulcospira': ('crawler', dict(bob_amount='0.0', move_time='Vector2(6, 10)', idle_time='Vector2(2, 6)', crowd_radius='Vector2(20, 8)', animation_fps='5.0', speed='2.0')),
     'japanese_crayfish': ('crawler', dict(bob_amount='0.5', move_time='Vector2(1, 3)', idle_time='Vector2(2, 5)', crowd_radius='Vector2(34, 8)', animation_fps='8.0', speed='8.0')),
     'sawagani': ('crab', dict(bob_amount='0.0', move_time='Vector2(0.8, 2.2)', idle_time='Vector2(1.2, 3.0)', wave_chance='0.40', wave_time='Vector2(1.5, 3.0)', crowd_radius='Vector2(30, 8)', animation_fps='9.0', speed='11.0'))}
COUNT = {'orange_medaka': 3, 'tamoroko': 2, 'japanese_dace': 2, 'japanese_bitterling': 2}


def camel(n): return 'Kp' + ''.join(w.capitalize() for w in n.split('_'))


def main():
    os.makedirs(ASSET, exist_ok=True); os.makedirs(SCN, exist_ok=True)
    rnd = random.Random(29112026); placed = []
    for n in sorted(SRC):
        src, kind, w, h = SRC[n]
        sheet = 'kp_%s_%s_%dx%d_4f.png' % (n, kind, w, h)
        shutil.copyfile(os.path.join(HD, src[1:]) if src.startswith('@') else os.path.join(R3, src), os.path.join(ASSET, sheet))
        p = P[n]; base, fields = (SW, p) if isinstance(p, dict) else ({'crawler': CR, 'crab': CB}[p[0]], p[1])
        lines = ['[gd_scene format=3]', '',
                 '[ext_resource type="PackedScene" path="%s" id="1_base"]' % base,
                 '[ext_resource type="Texture2D" path="res://assets/creatures/freshwater/koi_pond/%s" id="2_sheet"]' % sheet, '',
                 '[node name="%s" instance=ExtResource("1_base")]' % camel(n)]
        order = ['bob_amount', 'move_time', 'idle_time', 'wave_chance', 'wave_time', 'rest_time', 'crowd_radius']
        lines += ['%s = %s' % (k, fields[k]) for k in order if k in fields]
        lines += ['sheet = ExtResource("2_sheet")', 'frame_size = Vector2i(%d, %d)' % (w, h)]
        lines += ['%s = %s' % (k, fields[k]) for k in ('animation_fps', 'speed', 'area') if k in fields]
        open(os.path.join(SCN, 'kp_%s.tscn' % n), 'w', newline='\n').write('\n'.join(lines) + '\n')
        for i in range(COUNT.get(n, 1)):
            if base == SW:
                a = [float(v) for v in re.findall(r'[\d.]+', fields['area'])]
                pos = (rnd.uniform(40, 600), rnd.uniform(a[1] + h / 2, a[1] + a[3] - h / 2))
            else: pos = (rnd.uniform(40, 600), 266.0)
            placed.append((n, i, pos))
    # population of kp_aquarium.tscn
    s = open(AQ).read()
    assert 'koi_pond/kp_' not in s, 'kp_aquarium.tscn already has the creatures'
    ext, nodes = [], []
    for k, n in enumerate(sorted(SRC)):
        ext.append('[ext_resource type="PackedScene" path="res://scenes/creatures/freshwater/koi_pond/kp_%s.tscn" id="%d_%s"]' % (n, k + 3, n[:6]))
    ids = {n: '%d_%s' % (k + 3, n[:6]) for k, n in enumerate(sorted(SRC))}
    for n, i, (x, y) in placed:
        nodes.append('[node name="%s%s" parent="Creatures" unique_id=%d instance=ExtResource("%s")]\nposition = Vector2(%.1f, %.1f)\n'
                     % (camel(n), '' if i == 0 else str(i + 1), rnd.randint(10 ** 8, 2 * 10 ** 9), ids[n], x, y))
    i = s.index('\n[node name="KpAquarium"'); s = s[:i] + '\n' + '\n'.join(ext) + '\n' + s[i:]
    s = s.replace('id="2_cam"]\n\n[ext_resource', 'id="2_cam"]\n[ext_resource', 1)
    j = s.index('\n[node name="Food"'); s = s[:j] + '\n' + '\n'.join(nodes) + s[j:]
    s = s.replace('[gd_scene format=3]', '[gd_scene format=3]', 1)
    open(AQ, 'w', newline='\n').write(s)
    print(len(SRC), 'species,', len(placed), 'creatures placed')


if __name__ == '__main__': main()
