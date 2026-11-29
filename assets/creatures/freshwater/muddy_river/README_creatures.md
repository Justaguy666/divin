# Muddy river creatures (prefix `mr_`)

Big turbid rivers of the world: Mekong, Yangtze, Nile / Congo and the Amazon floodplain (bayou covers the US). House v3 style
(`.agents/tools/handdraw/batches/remake_v3_mr<N>.py`, shared fins in `mr_common.py`; install
`Claude outputs/pipeline_study/install/install_mr.py <modules>`, `ONLY=a,b` limits a run to approved species).
Photos per batch in `Claude outputs/pipeline_study/refs_mr<N>/` (iNaturalist). Shapes measured with `straight.py` (the photo
rotated level and scaled to the sprite frame, a 1 px grid, the sprite outline drawn over it) after looking at 4-6 photos per
species (Khoi 28 Nov 2026: the first pass was not observed closely enough and 16 species were redrawn).

## Status (all installed 28 Nov 2026)
| Batch | Species |
|---|---|
| mr1 Mekong | Mekong giant catfish 72x28, striped catfish 56x18, giant barb 72x36, Jullien's golden carp 58x24, Siamese tigerfish 44x26 |
| mr2 Mekong | wallago 70x20, giant snakehead 66x20, Asian redtail catfish 56x20, soldier river barb 46x22 |
| mr3 Yangtze | Chinese sturgeon 72x20, Chinese sucker 44x32 (banded juvenile), grass carp 56x20, silver carp 52x22, bighead carp 56x24, yellow catfish 40x16 |
| mr4 Nile / Congo | Nile bichir 56x12, elephantfish 48x20, tigerfish 52x18, electric catfish 40x16, Nile tilapia 44x24, African arowana 52x20, marbled lungfish 58x12 |
| mr5 Amazon | arapaima 72x24, redtail catfish 64x22, red-bellied piranha 34x24, silver arowana 64x18, South American lungfish 60x10 |
| mr6 floor | giant river prawn 56x18, Chinese pond mussel 26x14, Chinese mystery snail 22x20, matamata 44x16, snail-eating turtle 34x16 |

## Patch 29 Nov 2026
- 29 Nov 2026 patch: silver arowana (already in bw) replaced by the payara 62x22 (fan anal + adipose, remake_v3_mr7); Chinese pond mussel removed (no mussels) - its replacement is on hold.  Giants rebuilt at <= 64 px (remake_v3_mr9): Mekong giant catfish 64x25, giant barb 64x32, Chinese sturgeon 64x18, wallago 64x20, giant snakehead 64x20; arapaima 72x24 is the mr showpiece.  Softer scale lattices on grass carp, bighead, giant barb, arapaima.
- Fin audit / patch sheets replaced (fincheck.py, data/fin_patches.json, install_patch_2911.py): african_arowana, arapaima, bighead_carp, chinese_sturgeon, giant_barb, giant_snakehead, grass_carp, mekong_giant_catfish, payara, red_bellied_piranha, wallago.
