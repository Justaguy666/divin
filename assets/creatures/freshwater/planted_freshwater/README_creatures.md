# Planted freshwater – creature style (prefix `pf_`)

Biome look: lush, well-planted high-tech freshwater aquascapes (nature aquarium / Iwagumi / Dutch style). Crystal-clear water, vibrant green flora, rich contrasting ornamental fish, dwarf shrimp, and cleanup crew. Every creature follows these rules so the set reads as one cohesive biome.

## Shapes / rendering
- Form shading: light from above, rounded per column; outline = per-pixel dark shade of adjacent body tone, lit top edge one step lighter.
- High saturation, sparkling jewel-like tones for tetras, rasboras, rainbows, bettas, and dwarf gouramis.
- Translucent fins with delicate fin rays (alpha 180–225).
- Eyes: 1px deep dark pupil + 1px white or cream corneal catchlight; natural anatomical framing by skin tones (no artificial yellow cartoon rings).

## Sheets
- Swimmers: 6 rows E, SE, SW, W, NW, NE × 4 frames; tilt 20–25° (small schooling fish), 15–18° (deep-bodied gouramis / cichlids), 8–12° (angelfish / betta).
- Crawlers: 4 rows crawl_R, crawl_L, idle_R, idle_L × 4 frames. Bottom contact row touches floor ($y = H - 1$).
- File names: `pf_<name>_<swim|crawl>_<W>x<H>_4f.png`; matching `pf_<name>.aseprite` with one tag per row and 0.12 s frames.

## Roster (43 species: 30 swimmers, 13 crawlers)
| Group | Species (frame) |
|---|---|
| Tetras & Rasboras | neon tetra 32x28, cardinal tetra (in other biomes), ember tetra 32x28, rummy nose tetra 32x28, serpae tetra 32x28, black neon tetra 32x28, chili rasbora 32x28, harlequin rasbora 32x28, white cloud minnow 32x28, zebra danio 32x28, celestial pearl danio 32x28 |
| Barbs, Killifish & Livebearers | cherry barb 32x28, tiger barb 32x28, clown killifish 32x28, guppy 32x28, endler guppy 32x28, platy 32x28, swordtail 40x28, black molly 32x28 |
| Gouramis & Rainbows | dwarf gourami 36x32, honey gourami 36x32, sparkling gourami 32x28, pearl gourami 40x34, boesemani rainbow 40x34, neon rainbow 36x32, threadfin rainbow 40x34 |
| Centerpiece Cichlids & Showpieces | angelfish 44x44, betta 44x40, german blue ram 36x32, congo tetra 40x34, pea puffer 32x28, scarlet badis 32x28 |
| Dwarf Shrimps (Crawlers) | amano shrimp 40x18, cherry shrimp 32x16, ghost shrimp 32x16, Crystal Red Shrimp (Caridina cantonensis) 32x16 |
| Snails (Aquascaping Cleanup Crew) | mystery snail (Pomacea diffusa) 32x22, nerite snail (Neritina) 32x20, ramshorn snail (Planorbarius corneus) 32x20 |
| Bottom Feeders & Algae Eaters | otocinclus 32x16, bristlenose pleco 40x18, panda cory 32x18, kuhli loach 40x14, Siamese Algae Eater (Crossocheilus siamensis) 36x14, Dwarf Chain Loach (Yasuhikotakia sidthimunki) 36x14 |

## Aquarium (`scenes/aquarium/pf_aquarium.tscn`)
Populated with balanced schools of nano tetras/rasboras, showpiece cichlids/gouramis, and an active cleanup crew of dwarf shrimp, algae eaters, loaches, and cories patrolling the substrate.

## Patch 29 Nov 2026
- Fin audit / patch sheets replaced (fincheck.py, data/fin_patches.json, install_patch_2911.py): bristlenose_pleco, chili_rasbora, congo_tetra, ember_tetra, neon_tetra, panda_cory, rummy_nose_tetra, serpae_tetra, threadfin_rainbow.
