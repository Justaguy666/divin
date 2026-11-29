# Hillstream — creatures (prefix `hs_`)

Biome look: tropical Asian hill stream - fast, clear turquoise water over golden granite sand, smooth boulders and flat stones
coated in golden-brown biofilm, bamboo litter (see `assets/environments/freshwater/hillstream/README_hillstream.md`).  Aquarium
scene: `scenes/aquarium/hs_aquarium.tscn`.

**Status (27 Nov 2026): all 40 drawn (remake v3, batches hs1-hs9 approved by Khoi) and INSTALLED** - sheets here, scenes in `scenes/creatures/freshwater/hillstream/`, registered in `hs_aquarium.tscn` (52 instances, the small schooling fish 2-3 times), `.aseprite` per species (0 mismatches) (`.agents/tools/handdraw/remake_v3_hs*.py`, install `Claude outputs/pipeline_study/install/install_hs.py`).  Checked with `flickcheck.py` (fins fixed to the rest pose) and `spritesig.py` (no COPY / BUILD against the 489 sheets in the game; three own look-alikes redrawn: danio choprae / kyathit, annamia / vanmanenia, the crab).  Drawn by
hand on the house pipeline to `.agents/rules/creature_style_standard.md` and the coral reef rules (one mass where the fins carry
the body's colour, the animation moves only fins / limbs, never the body), each species traced from real photos and shown beside
them.  No species already in another biome (celestial pearl danio, zebra danio, cherry barb, kuhli loach, siamese algae eater,
dwarf chain loach, white cloud minnow, bee / amano shrimp and the nerite snail are in pf).  No snakes.

## Roster (40)
| Code | Species | Common name | Gait | Group |
| :--- | :--- | :--- | :---: | :--- |
| hs01 | *Sewellia lineolata* | Reticulated hillstream loach | crawl | hillstream loaches |
| hs02 | *Beaufortia kweichowensis* | Butterfly hillstream loach | crawl | hillstream loaches |
| hs03 | *Gastromyzon punctulatus* | Spotted borneo sucker | crawl | hillstream loaches |
| hs04 | *Pseudogastromyzon cheni* | Chinese hillstream loach | crawl | hillstream loaches |
| hs05 | *Vanmanenia pingchowensis* | Vanmanenia hillstream loach | crawl | hillstream loaches |
| hs06 | *Homaloptera orthogoniata* | Saddled hillstream loach | crawl | hillstream loaches |
| hs07 | *Annamia normani* | Annamia loach | crawl | loaches |
| hs08 | *Schistura mahnerti* | Mahnert's stone loach | crawl | loaches |
| hs09 | *Schistura balteata* | Banded stone loach | crawl | loaches |
| hs10 | *Botia almorhae* | Yoyo loach | swim | loaches |
| hs11 | *Rhinogobius zhoui* | Zhou's goby | crawl | gobies |
| hs12 | *Stiphodon ornatus* | Neon blue goby | crawl | gobies |
| hs13 | *Sicyopterus lagocephalus* | Red-tailed goby | crawl | gobies |
| hs14 | *Danio choprae* | Glowlight danio | swim | cyprinids |
| hs15 | *Danio kyathit* | Orange-finned danio | swim | cyprinids |
| hs16 | *Danio tinwini* | Gold-ring danio | swim | cyprinids |
| hs17 | *Devario aequipinnatus* | Giant danio | swim | cyprinids |
| hs18 | *Dawkinsia denisonii* | Denison barb | swim | cyprinids |
| hs19 | *Pethia nigrofasciata* | Black ruby barb | swim | cyprinids |
| hs20 | *Tanichthys micagemmae* | Vietnamese cardinal minnow | swim | cyprinids |
| hs21 | *Garra flavatra* | Panda garra | swim | cyprinids |
| hs22 | *Opsariichthys bidens* | Chinese hook-snout carp | swim | cyprinids |
| hs23 | *Zacco platypus* | Pale chub | swim | cyprinids |
| hs24 | *Acrossocheilus fasciatus* | Chinese barred barb | swim | cyprinids |
| hs25 | *Hampala macrolepidota* | Hampala barb | swim | cyprinids |
| hs26 | *Tor putitora* | Golden mahseer | swim | showpiece (72 px) |
| hs27 | *Badis ruber* | Burmese badis | swim | others |
| hs28 | *Glyptothorax trilineatus* | Three-lined torrent catfish | crawl | catfish |
| hs29 | *Akysis vespa* | Wasp stream catfish | crawl | catfish |
| hs30 | *Liobagrus styani* | Chinese torrent catfish | crawl | catfish |
| hs31 | *Channa bleheri* | Rainbow snakehead | swim | others |
| hs32 | *Mastacembelus armatus* | Zig-zag spiny eel | swim | others (static body) |
| hs33 | *Atyopsis moluccensis* | Bamboo shrimp | crawl | crustaceans |
| hs34 | *Macrobrachium nipponense* | Oriental river prawn | crawl | crustaceans |
| hs35 | *Sinopotamon yangtsekiense* | Chinese freshwater crab | crawl | crustaceans (wave) |
| hs36 | *Sulcospira hainanensis* | Hainan stream snail | crawl | molluscs |
| hs37 | *Clithon corona* | Horned nerite | crawl | molluscs |
| hs38 | *Brotia pagodula* | Pagoda snail | crawl | molluscs |
| hs39 | *Paramesotriton deloustali* | Vietnamese warty newt | crawl | amphibians |
| hs40 | *Platysternon megacephalum* | Big-headed turtle | crawl | reptiles |

## Sheets
| Sheet | Size | Rows |
| :--- | :---: | :--- |
| hs_acrossocheilus_fasciatus_swim_44x22_4f.png | 44x22 | swim |
| hs_akysis_vespa_move_32x12_4f.png | 32x12 | move, idle |
| hs_annamia_normani_move_40x12_4f.png | 40x12 | move, idle |
| hs_atyopsis_moluccensis_move_40x16_4f.png | 40x16 | move, idle |
| hs_badis_ruber_swim_30x20_4f.png | 30x20 | swim |
| hs_beaufortia_kweichowensis_move_32x14_4f.png | 32x14 | move, idle |
| hs_botia_almorhae_swim_44x18_4f.png | 44x18 | swim |
| hs_brotia_pagodula_move_24x22_4f.png | 24x22 | move, idle |
| hs_channa_bleheri_swim_44x16_4f.png | 44x16 | swim |
| hs_clithon_corona_move_20x14_4f.png | 20x14 | move, idle |
| hs_danio_choprae_swim_34x18_4f.png | 34x18 | swim |
| hs_danio_kyathit_swim_34x18_4f.png | 34x18 | swim |
| hs_danio_tinwini_swim_32x18_4f.png | 32x18 | swim |
| hs_dawkinsia_denisonii_swim_44x16_4f.png | 44x16 | swim |
| hs_devario_aequipinnatus_swim_46x20_4f.png | 46x20 | swim |
| hs_garra_flavatra_swim_40x16_4f.png | 40x16 | swim |
| hs_gastromyzon_punctulatus_move_34x14_4f.png | 34x14 | move, idle |
| hs_glyptothorax_trilineatus_move_44x14_4f.png | 44x14 | move, idle |
| hs_hampala_macrolepidota_swim_54x22_4f.png | 54x22 | swim |
| hs_homaloptera_orthogoniata_move_44x14_4f.png | 44x14 | move, idle |
| hs_liobagrus_styani_move_42x14_4f.png | 42x14 | move, idle |
| hs_macrobrachium_nipponense_move_50x16_4f.png | 50x16 | move, idle |
| hs_mastacembelus_armatus_swim_64x12_4f.png | 64x12 | swim |
| hs_opsariichthys_bidens_swim_50x20_4f.png | 50x20 | swim |
| hs_paramesotriton_deloustali_move_40x14_4f.png | 40x14 | move, idle |
| hs_pethia_nigrofasciata_swim_32x22_4f.png | 32x22 | swim |
| hs_platysternon_megacephalum_move_46x14_4f.png | 46x14 | move, idle |
| hs_pseudogastromyzon_cheni_move_38x14_4f.png | 38x14 | move, idle |
| hs_rhinogobius_zhoui_move_34x14_4f.png | 34x14 | move, idle |
| hs_schistura_balteata_move_40x14_4f.png | 40x14 | move, idle |
| hs_schistura_mahnerti_move_40x14_4f.png | 40x14 | move, idle |
| hs_sewellia_lineolata_move_38x14_4f.png | 38x14 | move, idle |
| hs_sicyopterus_lagocephalus_move_40x14_4f.png | 40x14 | move, idle |
| hs_sinopotamon_yangtsekiense_move_36x20_4f.png | 36x20 | move, idle, wave |
| hs_stiphodon_ornatus_move_32x14_4f.png | 32x14 | move, idle |
| hs_sulcospira_hainanensis_move_22x20_4f.png | 22x20 | move, idle |
| hs_tanichthys_micagemmae_swim_28x14_4f.png | 28x14 | swim |
| hs_tor_putitora_swim_72x28_4f.png | 72x28 | swim |
| hs_vanmanenia_pingchowensis_move_40x12_4f.png | 40x12 | move, idle |
| hs_zacco_platypus_swim_46x20_4f.png | 46x20 | swim |

## Patch 29 Nov 2026
- Fin audit / patch sheets replaced (fincheck.py, data/fin_patches.json, install_patch_2911.py): badis_ruber, channa_bleheri, stiphodon_ornatus.
