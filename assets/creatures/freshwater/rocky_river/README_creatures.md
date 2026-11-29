# Rocky river creatures (prefix `rr_`)

European rocky rivers (Alps, Danube, Balkans, Britain), built in the house v3 style
(`.agents/tools/handdraw/batches/remake_v3_rr<N>.py`, install `Claude outputs/pipeline_study/install/install_rr.py <modules>`).
Photos per batch in `Claude outputs/pipeline_study/refs_rr<N>/` (iNaturalist).  Every fish body traced from a side-view photo on a
grid (`rr_common.traced()`: photo points scaled by body length, the axis levelled); colours and marks only from the photo.
Rules learned here (Khoi 28 Nov 2026): the back colour runs over the head to the snout (`rr_common.hd()`); a bent fish in a photo
is drawn with a straight axis.

Planned 33 species (Khoi ok 28 Nov 2026):
- rr1 salmonids: brown trout, marble trout, softmouth trout, Atlantic salmon, European grayling, huchen (showpiece)
- rr2 big cyprinids: barbel, nase, chub, dace, asp, ide
- rr3 small fish: Eurasian minnow, gudgeon, bleak, Mediterranean barbel, souffia, golden spined loach
- rr4 Danube bottom fish: zingel, streber, schraetzer, Danube roach, river lamprey, sterlet
- rr5 floor: white-clawed crayfish, stone crayfish, river crab (Potamon), freshwater pearl mussel, river nerite, river limpet, Gammarus
- rr6 insect nymphs: stonefly nymph (Perla), flat-headed mayfly nymph (Ecdyonurus)

## Status
| Batch | Species | Installed |
|---|---|---|
| rr1 | brown trout 52x22, marble trout 58x20, softmouth trout 46x18 (front half traced, tail cut in the photo), Atlantic salmon 62x20, European grayling 56x24, huchen 72x22 | 28 Nov 2026 |
| rr2 | barbel 58x24, nase 50x20, chub 50x22, dace 42x18, asp 60x24, ide 50x26 | 28 Nov 2026 |
| rr3 | Eurasian minnow 34x14, gudgeon 40x14, bleak 42x14, Mediterranean barbel 42x16, souffia 38x16, golden spined loach 38x12 (straight axis, Khoi fix) | 28 Nov 2026 |
| rr4 | zingel 52x14, streber 40x12, schraetzer 44x18, Danube roach 48x22, river lamprey 58x12 (drawn 4 px deep), sterlet 64x18 | 28 Nov 2026 |
| rr5 | white-clawed crayfish 40x16, stone crayfish 34x14, river crab 34x16 (3 rows), pearl mussel 28x12, river nerite 16x12, river limpet 14x8, Gammarus 22x12 | 28 Nov 2026 |
| rr6 | stonefly nymph 32x10, mayfly nymph 26x8 | 28 Nov 2026 |

## Patch 29 Nov 2026
- 29 Nov 2026 patch: gammarus, mayfly nymph, stonefly nymph and pearl mussel left the roster (no insects, too-small crustaceans or mussels); in their place freshwater blenny 40x14, round goby 40x16, zander 56x16 (remake_v3_rr7) and Balkan terrapin 40x16 (own pose: striped neck raised).  Asp, chub, dace, Danube roach, nase and bleak redrawn with their own species marks (remake_v3_rr8).  Huchen 72x22 is the rr showpiece.
- Fin audit / patch sheets replaced (fincheck.py, data/fin_patches.json, install_patch_2911.py): asp, balkan_terrapin, bleak, chub, dace, danube_roach, eurasian_minnow, freshwater_blenny, golden_spined_loach, gudgeon, mediterranean_barbel, nase, round_goby, schraetzer, streber, zander.
