# Coral Reef — creatures (prefix `ce_`)

Biome look: shallow tropical Indo-Pacific coral reef - bright turquoise water, strong rays and caustics, white coral sand, hard and
soft corals, sea fans and anemones (see `assets/environments/marine/coral_reef/README_coral_reef.md`).  Aquarium scene:
`scenes/aquarium/ce_aquarium.tscn`.

**Status (27 Nov 2026): remake v3, installed.** All 40 creatures were drawn by hand on the house pipeline and checked against
`.agents/rules/creature_style_standard.md` in 7 batches approved by Khoi (`.agents/tools/handdraw/remake_v3_ce1.py` .. `ce7.py`),
each compared side by side with real photos (refs in `Claude outputs/pipeline_study/refs_ce1` .. `refs_ce7`, Wikimedia Commons).
No species already in another biome (lionfish, moray, banded coral shrimp, soldier / squirrelfish, cardinalfish and groupers are in
uc).  Species that need a class the game does not have yet (jellyfish, squids, corals, anemones, giant clam, garden eels) are left
out; anemones and the giant clam are decorations of the environment.  The biome had no creature scenes before: the 40 scenes were
created in `scenes/creatures/marine/coral_reef/` (swimmer_base / crawler_base / crab_scurrier, as in sp) and registered in
`scenes/aquarium/ce_aquarium.tscn`.

Rules kept and added in this biome:
- **One mass (new, Khoi 27 Nov):** where the fins carry the body's colour or pattern (most reef fish), body and fins are one mass -
  no seam outline between them (`solidfin.Solid`).
- **Fins only (new, Khoi 27 Nov):** the animation moves the fins (and legs, claws, antennae, gills, arm tips), never the body; the
  body pixels are the same in every frame (`solidfin.flutter`, `pectoral.flap_pectoral`).
- No mouths (rule G); every creature has a clear eye that is not too big (`remake_v3_ce4.clear_eye`), except Anna's chromodoris,
  whose eyes are hidden under the skin (Khoi); side-on views (front-on for the boxer crab); eels keep a static body and ripple
  their folds; frame 2 = frame 0.
- The hawksbill turtle 72x34, the blacktip reef shark and the spotted eagle ray 72 px are the showpieces.  The clown frogfish has
  ONE pair of paddle-like pectoral fins, the belly on the floor (Khoi).

Installed sizes:

| Sheet | Kind | Size |
| :--- | :---: | :---: |
| `ce_bird_wrasse` | swim | 40x14 |
| `ce_blacktip_reef_shark` | swim | 72x24 |
| `ce_blue_green_chromis` | swim | 26x18 |
| `ce_blue_tang` | swim | 38x24 |
| `ce_boxer_crab` | move | 34x14 |
| `ce_bumphead_parrotfish` | swim | 48x30 |
| `ce_chromodoris_annae` | move | 36x14 |
| `ce_cleaner_wrasse` | swim | 30x10 |
| `ce_clown_frogfish` | move | 30x22 |
| `ce_clown_triggerfish` | swim | 40x26 |
| `ce_copperband_butterflyfish` | swim | 36x28 |
| `ce_emperor_angelfish` | swim | 42x30 |
| `ce_flamboyant_cuttlefish` | move | 38x20 |
| `ce_flame_angelfish` | swim | 30x20 |
| `ce_foxface_rabbitfish` | swim | 36x22 |
| `ce_harlequin_shrimp` | move | 34x18 |
| `ce_harlequin_sweetlips` | swim | 32x18 |
| `ce_hawksbill_turtle` | swim | 72x34 |
| `ce_leaf_scorpionfish` | move | 30x24 |
| `ce_longfin_batfish` | swim | 34x30 |
| `ce_longnose_butterflyfish` | swim | 36x26 |
| `ce_lyretail_anthias` | swim | 32x18 |
| `ce_mandarin_dragonet` | swim | 30x16 |
| `ce_moorish_idol` | swim | 34x34 |
| `ce_napoleon_wrasse` | swim | 56x26 |
| `ce_ocellaris_clownfish` | swim | 30x18 |
| `ce_orangespine_unicornfish` | swim | 40x24 |
| `ce_peacock_mantis_shrimp` | move | 42x18 |
| `ce_picasso_triggerfish` | swim | 38x24 |
| `ce_porcupinefish` | swim | 36x22 |
| `ce_ribbon_eel` | swim | 64x16 |
| `ce_ribbontail_ray` | move | 50x12 |
| `ce_royal_gramma` | swim | 26x14 |
| `ce_skunk_cleaner_shrimp` | move | 38x16 |
| `ce_spotted_eagle_ray` | swim | 72x30 |
| `ce_tasselled_wobbegong` | move | 60x14 |
| `ce_trumpetfish` | swim | 64x12 |
| `ce_yellow_boxfish` | swim | 32x22 |
| `ce_yellow_seahorse` | swim | 20x40 |
| `ce_yellow_tang` | swim | 32x26 |

## Roster (40)
| Code | Species | Common name | Gait | Group |
| :--- | :--- | :--- | :---: | :--- |
| ce01 | *Eretmochelys imbricata* | Hawksbill sea turtle / Đồi mồi | swim | showpiece (72 px) |
| ce02 | *Cheilinus undulatus* | Humphead (Napoleon) wrasse / Cá Napoleon | swim | big |
| ce03 | *Bolbometopon muricatum* | Bumphead parrotfish / Cá mó đầu gù | swim | big |
| ce04 | *Carcharhinus melanopterus* | Blacktip reef shark / Cá mập rạn vây đen | swim | big |
| ce05 | *Aetobatus ocellatus* | Spotted eagle ray / Cá đuối đại bàng đốm | swim | big |
| ce06 | *Paracanthurus hepatus* | Blue tang / Cá đuôi gai xanh | swim | surgeons |
| ce07 | *Zebrasoma flavescens* | Yellow tang / Cá đuôi gai vàng | swim | surgeons |
| ce08 | *Naso lituratus* | Orangespine unicornfish / Cá kỳ lân gai cam | swim | surgeons |
| ce09 | *Siganus vulpinus* | Foxface rabbitfish / Cá dìa mặt cáo | swim | surgeons |
| ce10 | *Platax teira* | Longfin batfish / Cá dơi vây dài | swim | surgeons |
| ce11 | *Pomacanthus imperator* | Emperor angelfish / Cá thần tiên hoàng đế | swim | deep-bodied |
| ce12 | *Centropyge loricula* | Flame angelfish / Cá thần tiên lửa | swim | deep-bodied |
| ce13 | *Chelmon rostratus* | Copperband butterflyfish / Cá bướm copperband | swim | deep-bodied |
| ce14 | *Forcipiger flavissimus* | Longnose butterflyfish / Cá bướm mõm dài | swim | deep-bodied |
| ce15 | *Zanclus cornutus* | Moorish idol / Cá thù lù | swim | deep-bodied |
| ce16 | *Rhinecanthus aculeatus* | Picasso triggerfish / Cá bò Picasso | swim | odd shapes |
| ce17 | *Balistoides conspicillum* | Clown triggerfish / Cá bò hề | swim | odd shapes |
| ce18 | *Ostracion cubicus* | Yellow boxfish / Cá nóc hộp vàng | swim | odd shapes |
| ce19 | *Diodon holocanthus* | Porcupinefish / Cá nóc nhím | swim | odd shapes |
| ce20 | *Aulostomus chinensis* | Trumpetfish / Cá mõm kèn | swim | odd shapes |
| ce21 | *Hippocampus kuda* | Yellow seahorse / Cá ngựa vàng | swim | odd shapes |
| ce22 | *Rhinomuraena quaesita* | Ribbon eel / Cá chình ruy băng | swim | odd shapes |
| ce23 | *Amphiprion ocellaris* | Ocellaris clownfish / Cá hề | swim | small |
| ce24 | *Synchiropus splendidus* | Mandarin dragonet / Cá thiên đường | swim | small |
| ce25 | *Gramma loreto* | Royal gramma | swim | small |
| ce26 | *Labroides dimidiatus* | Bluestreak cleaner wrasse / Cá bàng chài dọn vệ sinh | swim | small |
| ce27 | *Gomphosus varius* | Bird wrasse / Cá bàng chài mỏ chim | swim | small |
| ce28 | *Chromis viridis* | Blue-green chromis / Cá thia xanh | swim | small |
| ce29 | *Pseudanthias squamipinnis* | Lyretail anthias / Cá anthias cam | swim | small |
| ce30 | *Plectorhinchus chaetodonoides* | Harlequin sweetlips / Cá kẽm | swim | small |
| ce31 | *Taeniura lymma* | Bluespotted ribbontail ray / Cá đuối chấm xanh | crawl | floor fish |
| ce32 | *Eucrossorhinus dasypogon* | Tasselled wobbegong / Cá mập thảm tua | crawl | floor fish |
| ce33 | *Antennarius maculatus* | Clown frogfish / Cá ếch hề | crawl | floor fish |
| ce34 | *Taenianotus triacanthus* | Leaf scorpionfish / Cá mù làn lá | crawl | floor fish |
| ce35 | *Lysmata amboinensis* | Skunk cleaner shrimp / Tôm dọn vệ sinh | crawl | crustaceans |
| ce36 | *Hymenocera picta* | Harlequin shrimp / Tôm harlequin | crawl | crustaceans |
| ce37 | *Odontodactylus scyllarus* | Peacock mantis shrimp / Tôm tít công | crawl | crustaceans |
| ce38 | *Lybia tessellata* | Boxer crab / Cua võ sĩ | crawl | crustaceans (wave: pom-poms) |
| ce39 | *Chromodoris annae* | Anna's chromodoris / Sên biển Chromodoris | crawl | molluscs |
| ce40 | *Metasepia pfefferi* | Flamboyant cuttlefish / Mực nang flamboyant | crawl | molluscs |

## Patch 29 Nov 2026
- Fin audit / patch sheets replaced (fincheck.py, data/fin_patches.json, install_patch_2911.py): cleaner_wrasse, mandarin_dragonet, ocellaris_clownfish, porcupinefish.
