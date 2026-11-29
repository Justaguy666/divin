# Rift lake creatures (prefix `rl_`)

African Great Lakes fauna (Malawi, Tanganyika, Victoria), built batch by batch in the house v3 style
(`.agents/tools/handdraw/batches/remake_v3_rl<N>.py`, install `Claude outputs/pipeline_study/install/install_rl.py <module>`).
Photos per batch in `Claude outputs/pipeline_study/refs_rl<N>/` (iNaturalist / Wikimedia Commons).
Real proportions first: every body traced from a side-view photo on a grid, the fish level (Khoi 28 Nov 2026). Many cichlids
share a body plan - each species must differ in BUILD (head, depth, snout, fins), not only colour; run spritesig after each batch.

Planned 40 species (Khoi ok 28 Nov 2026):
- rl1 Malawi mbuna: yellow lab, demasoni, red zebra, Melanochromis auratus, Cynotilapia afra, Labeotropheus trewavasae
- rl2 Malawi open water: Aulonocara peacock, Copadichromis borleyi, Nimbochromis venustus, Fossorochromis rostratus, Malawi eye-biter, Protomelas taeniolatus
- rl3 Tanganyika rock: Tropheus duboisi, Tropheus moorii, Neolamprologus brichardi, Julidochromis regani, lemon cichlid, Altolamprologus calvus
- rl4 Tanganyika sand / shell dwellers: N. multifasciatus, Lamprologus ocellatus, Enantiopus melanogenys, Xenotilapia, Cyprichromis leptosoma, Paracyprichromis
- rl5 big fish: frontosa, emperor cichlid (showpiece), Nile perch (showpiece), Lates mariae
- rl6 Victoria and shoals: Pundamilia nyererei, Astatotilapia latifasciata, Tanganyika killifish, usipa, Tanganyika sardine
- rl7 catfish / floor fish: Synodontis multipunctatus, Synodontis petricola, African spiny eel (Mastacembelus)
- rl8 floor: Neothauma snail, Tiphobia snail, Platythelphusa crab, Potamonautes crab, Limnocaridina shrimp, Pelusios turtle

## Status
| Batch | Species | Installed |
|---|---|---|
| rl1 | yellow lab 40x22, demasoni 34x20, red zebra 40x24 (female), Melanochromis auratus 42x20, Cynotilapia afra 40x22, Labeotropheus trewavasae 42x22 | 28 Nov 2026 |
| rl2 | peacock 42x24, Copadichromis borleyi 40x26, Nimbochromis venustus 52x26, Fossorochromis rostratus 52x20, Malawi eye-biter 46x22, red empress 42x24 | 28 Nov 2026 |
| rl3 | Tropheus duboisi 36x22, Tropheus moorii 42x20, Neolamprologus brichardi 40x20, Julidochromis regani 42x16, lemon cichlid 38x18, Altolamprologus calvus 40x26 | 28 Nov 2026 |
| rl4 | N. multifasciatus 26x14, Lamprologus ocellatus 28x16, Enantiopus melanogenys 46x16 (no clear photo), Xenotilapia flavipinnis 32x14, Cyprichromis leptosoma 40x16, Paracyprichromis nigripinnis 38x16 | 28 Nov 2026 |
| rl5 | frontosa 52x30 (rounded forehead over the mouth, Khoi fix), emperor cichlid 72x28 (wedge, flat belly, Khoi fix), Nile perch 72x30, Lates mariae 52x20 | 28 Nov 2026 |
| rl6 | Pundamilia nyererei 36x20 (female colours, Khoi fix), zebra obliquidens 36x20 (no red, Khoi fix), Tanganyika killifish 40x16, usipa 34x12, Tanganyika sardine 36x14 | 28 Nov 2026 |
| rl7 | Synodontis multipunctatus 42x22, Synodontis petricola 34x20, African spiny eel 56x16 | 28 Nov 2026 |
| rl8 | Neothauma 26x20, Tiphobia 26x20, Platythelphusa 30x16 (3 rows), Potamonautes 38x18 (3 rows), Limnocaridina 26x10 (no photos), Pelusios 38x16 | 28 Nov 2026 |

42 species (the plan's batch sizes added up to 42, not 40).

## Patch 29 Nov 2026
- 29 Nov 2026 patch: emperor cichlid 72x28 -> 64x25 (remake_v3_wide1); the Nile perch 72x30 is the rl showpiece.
- Fin audit / patch sheets replaced (fincheck.py, data/fin_patches.json, install_patch_2911.py): emperor_cichlid, usipa.
