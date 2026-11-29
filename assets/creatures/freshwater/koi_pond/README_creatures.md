# Koi Pond — creature style (prefix `kp_`)

Biome look: a calm Japanese garden pond with jade-green water, lily pads, stems and a dark mud floor. The roster is the garden-pond
fauna of Japan: koi varieties and fancy goldfish as the showpieces, with native pond and stream fish, a pond turtle, freshwater crab,
crayfish, prawn and snails.

**Status (29 Nov 2026): installed.** 30 species, all approved by Khoi.
- **Round 3 (hand-painted to the Oranda R3 benchmark)**: oranda, ryukin, ranchu, black moor, pearlscale, shubunkin (production body,
  new fins), butterfly koi (round 6, longfin anatomy after the Kloubec judging guide: pectorals on a shoulder, tail ~ pectoral
  length, long low dorsal), kohaku, taisho sanke, showa, yamabuki ogon, asagi, comet, and the Japanese crayfish.  Scripts:
  `.agents/tools/handdraw/batches/kp_round3/<name>_r3/` (`butterfly_koi_r6/`); review sheets in `Claude outputs/pipeline_study/round/`.  Each is its own build (no shared body),
  fins are continuous membranes with a few rays, swim animation moves only the fins (A-B-A-C), no back highlight.
- **Kept as drawn (remake v3, `remake_v3_kp*.py`)**: wild carp, dark chub, dojo loach, Japanese bitterling, Japanese catfish,
  Japanese dace, Japanese pond turtle, lake prawn, mystery snail, orange medaka, rhinogobius, sawagani, semisulcospira, tamoroko,
  white-spotted char, yamame.
- **Roster change**: the pond mussel was dropped (no mussels in the game) and replaced by the Japanese crayfish (zarigani).

Install: `.agents/tools/handdraw/batches/install_kp.py` (sheets, the 30 scenes in `scenes/creatures/freshwater/koi_pond/`, the
population of `scenes/aquarium/kp_aquarium.tscn`); `.agents/tools/handdraw/batches/kp_aseprite.lua` (the .aseprite files, checked
pixel by pixel).  Behaviour parameters were taken from installed species of the same kind.  The environment stays
`available = false` in `data/environments/kp.tres` until Khoi opens it.

| Sheet | Kind | Size |
| :--- | :---: | :---: |
| `kp_asagi` | swim | 56x24 |
| `kp_black_moor` | swim | 48x32 |
| `kp_butterfly_koi` | swim | 64x28 |
| `kp_comet_goldfish` | swim | 46x24 |
| `kp_dark_chub` | swim | 48x16 |
| `kp_dojo_loach` | swim | 46x10 |
| `kp_japanese_bitterling` | swim | 40x18 |
| `kp_japanese_catfish` | swim | 60x14 |
| `kp_japanese_crayfish` | move | 32x14 |
| `kp_japanese_dace` | swim | 48x14 |
| `kp_japanese_pond_turtle` | move | 40x16 |
| `kp_kohaku` | swim | 56x24 |
| `kp_lake_prawn` | move | 40x14 |
| `kp_mystery_snail` | move | 24x22 |
| `kp_oranda` | swim | 48x32 |
| `kp_orange_medaka` | swim | 30x10 |
| `kp_pearlscale` | swim | 48x32 |
| `kp_ranchu` | swim | 48x32 |
| `kp_rhinogobius` | swim | 40x12 |
| `kp_ryukin` | swim | 48x32 |
| `kp_sawagani` | move | 28x14 |
| `kp_semisulcospira` | move | 18x20 |
| `kp_showa` | swim | 56x24 |
| `kp_shubunkin` | swim | 50x24 |
| `kp_taisho_sanke` | swim | 56x24 |
| `kp_tamoroko` | swim | 40x12 |
| `kp_white_spotted_char` | swim | 52x18 |
| `kp_wild_carp` | swim | 60x24 |
| `kp_yamabuki_ogon` | swim | 56x24 |
| `kp_yamame` | swim | 50x18 |

## Patch 29 Nov 2026
- 29 Nov 2026 patch: light clean pass on the natives (kp_natives_clean: lone speckles and 1 px band breaks removed, no pale streak on tamoroko).
- Fin audit / patch sheets replaced (fincheck.py, data/fin_patches.json, install_patch_2911.py): dark_chub, dojo_loach, japanese_bitterling, japanese_catfish, japanese_dace, orange_medaka, rhinogobius, tamoroko, wild_carp, yamame.
