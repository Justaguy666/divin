# Cold Seep — creature style (prefix `sp_`)

Biome look: deep-sea extreme cold seep / methane seep biome (400–3000m depth), featuring methane gas bubbles, brine pools, asphalt/oil seeps, carbonate chimneys, gas hydrate mounds, and dense chemosynthetic microbial mats. Water is dark teal (`#0c1a1a`, avg L ~0.19) fading to near-pitch abyss. Sprites rely on snow whites, pale creams, bioluminescent photophores (cyan/blue/red/yellow), deep ruby reds, and high-contrast reflective eyes.

**Status (26 Nov 2026): remake v3, installed.** All 41 creatures were drawn by hand and checked against
`.agents/rules/creature_style_standard.md` in 7 batches approved by Khoi (`.agents/tools/handdraw/remake_v3_sp1.py` .. `sp7.py`),
each compared side by side with real photos (refs in `Claude outputs/pipeline_study/refs_sp4` .. `refs_sp7`).  The biome had no
creature scenes before: the 41 scenes were created in `scenes/creatures/special/cold_seep/` (swimmer_base / crawler_base /
crab_scurrier, as in uc) and registered in `scenes/aquarium/sp_aquarium.tscn`.  Rules kept: no mouths (rule G) except the six jaw
fish (black swallower, stoplight loosejaw, fangtooth, viperfish, pelican eel, humpback anglerfish); eels, hagfish and whip tails
keep a static body and ripple their folds; the thorny skate keeps a still disc and only its edge undulates (rule J).  The giant
grenadier 72x26 is the showpiece.  The deep-sea octopus takes the approved uc octopus pose and animation (Khoi), re-coloured and
warted.  Five species wait in the reserve list (no class yet) together with the three sessile species and the tubeworm; the giant
isopod (already in uc) was replaced by the methane ice worm; the roster is 41 since the blind lobster was added.  Installed sizes:

| Sheet | Kind | Size |
| :--- | :---: | :---: |
| `sp_barreleye` | swim | 38x22 |
| `sp_bigfin_eelpout` | move | 44x14 |
| `sp_black_hagfish` | swim | 56x12 |
| `sp_black_swallower` | swim | 40x20 |
| `sp_blacktail_snailfish` | swim | 36x18 |
| `sp_blind_lobster` | move | 46x16 |
| `sp_blob_sculpin` | move | 48x20 |
| `sp_blue_chimaera` | swim | 60x24 |
| `sp_deep_sea_octopus` | move | 38x26 |
| `sp_deep_sea_spider_crab` | move | 46x26 |
| `sp_dover_sole` | move | 48x12 |
| `sp_fangtooth` | swim | 34x22 |
| `sp_fragile_pink_urchin` | move | 24x16 |
| `sp_ghost_catshark` | swim | 58x18 |
| `sp_giant_amphipod` | move | 38x18 |
| `sp_giant_cusk_eel` | swim | 50x18 |
| `sp_giant_grenadier` | swim | 72x26 |
| `sp_giant_sea_spider` | move | 38x22 |
| `sp_humpback_anglerfish` | swim | 36x28 |
| `sp_methane_ice_worm` | move | 30x10 |
| `sp_northern_cutthroat_eel` | swim | 56x14 |
| `sp_orange_roughy` | swim | 40x28 |
| `sp_pacific_blackdragon` | swim | 56x14 |
| `sp_patagonian_toothfish` | swim | 60x22 |
| `sp_pelican_eel` | swim | 64x18 |
| `sp_pink_sea_toad` | move | 32x20 |
| `sp_red_deepsea_crab` | move | 44x22 |
| `sp_sablefish` | swim | 56x20 |
| `sp_scarlet_shrimp` | move | 46x18 |
| `sp_sea_pig` | move | 34x18 |
| `sp_seep_eelpout` | move | 46x14 |
| `sp_shortspine_thornyhead` | swim | 46x20 |
| `sp_spiny_king_crab` | move | 44x22 |
| `sp_stoplight_loosejaw` | swim | 48x16 |
| `sp_tanner_crab` | move | 44x16 |
| `sp_thorny_skate` | move | 52x14 |
| `sp_tripodfish` | move | 44x22 |
| `sp_viperfish` | swim | 52x16 |
| `sp_white_squat_lobster` | move | 42x22 |
| `sp_white_whelk` | move | 30x16 |
| `sp_yeti_crab` | move | 30x20 |

## Species Roster Structure (Full 40 Species; 41 since 26 Nov 2026)
- **Part 1 (Batch 1 & 2: sp01–sp25)**: 10 Swimmers + 15 Crawlers (all vetted, even dimensions, contact y=H-1, 0 dithering).
- **Part 2 (Batch 3: sp26–sp40)**: 9 Swimmers + 6 Crawlers (vetted against the 4 core criteria: public aquarium value, commercial/culinary value, natural aesthetic wonder, and endemic/non-overlapping cold seep ecology; built using solid-volume continuous geometry).

### Complete 40-Species Roster
| Code | Species | Common Name | Gait | Size | Niche / Role |
| :--- | :--- | :--- | :---: | :---: | :--- |
| sp01 | *Aristaeopsis edwardsiana* | Scarlet shrimp / Tôm đỏ Carabinero | crawl | 46x18 | Commercial luxury prawn, brilliant scarlet |
| sp02 | *Scotoplanes globosa* | Sea pig / Heo biển | crawl | 34x18 | Pink-violet walking sea cucumber, tube-foot legs, dorsal "ears" |
| sp03 | *Chiasmodon niger* | Black swallower / Cá nuốt đen | swim | 48x24 | Deep predator with distensible gut |
| sp04 | *Careproctus melanurus* | Blacktail snailfish / Cá ốc đuôi đen | swim | 40x22 | Pale pink snailfish with jet-black tail |
| sp05 | *Psychrolutes phrictus* | Blob sculpin / Cá bống mỡ | crawl | 48x20 | Benthic soft-bodied sculpin |
| sp06 | *Chaceon quinquedens* | Red deepsea crab / Cua đỏ tầng sâu | crawl | 44x22 | Commercial deep-sea crab |
| sp07 | *Chionoecetes tanneri* | Tanner crab / Cua tuyết đáy rãnh | crawl | 44x16 | Commercial grooved snow crab |
| sp08 | *Dissostichus eleginoides* | Patagonian toothfish / Cá tuyết răng Chile | swim | 58x22 | Commercial apex predator (Chilean seabass) |
| sp09 | *Eurythenes gryllus* | Giant amphipod / Bọ chân hai khổng lồ | crawl | 38x18 | Scavenger amphipod, pale peach |
| sp10 | *Apristurus manis* | Ghost catshark / Cá mập mèo ma | swim | 58x22 | Pale ghost shark with reflective eyes |
| sp11 | *Spectrunculus grandis* | Giant cusk-eel / Cá chình cusk khổng lồ | swim | 50x26 | Pale gold cusk-eel, undulating fins |
| sp12 | *Albatrossia pectoralis* | Giant grenadier / Cá đuôi chuột khổng lồ | swim | 58x30 | Macrourid rattail with giant eyes |
| sp13 | *Graneledone boreopacifica* | Deep-sea octopus / Bạch tuộc sần đáy sâu | crawl | 38x26 | Warty purple octopus, coiled arms |
| sp14 | *Lycodes cortezianus* | Bigfin eelpout / Cá nheo vây lớn | crawl | 44x14 | Pale striped benthic eelpout |
| sp15 | *Munidopsis sp.* | Squat lobster / Tôm hùm ngồi trắng ngà | crawl | 42x22 | Chemosynthetic vent/seep white squat lobster |
| sp16 | *Neptunea amianta* | White whelk / Ốc ngà đáy sâu | crawl | 30x16 | Thick ivory predatory/scavenger gastropod |
| sp17 | *Synaphobranchus kaupii* | Northern cutthroat eel / Chình cắt họng | swim | 56x18 | Low-gill slitted demersal eel |
| sp18 | *Pachycara bulbiceps* | Seep eelpout / Cá nheo suối lạnh | crawl | 46x14 | Endemic cold seep zoarcid |
| sp19 | *Paralomis multispina* | Deep-sea spiny king crab / Cua hoàng đế gai | crawl | 44x22 | Spiny lithodid king crab |
| sp20 | *Chaunacops coloratus* | Pink sea toad / Cá cóc biển hồng | crawl | 32x20 | Benthic chaunacid "walking" fish |
| sp21 | *Hydrolagus trolli* | Pointy-nosed blue chimaera / Cá mập ma xanh | swim | 54x28 | Luminous blue chimaera with wing pectorals |
| sp22 | *Rochinia crassa* | Deep-sea spider crab / Cua nhện gai mập | crawl | 46x26 | Long-legged majoid crab |
| sp23 | *Anoplopoma fimbria* | Sablefish / Cá than đen Thái Bình Dương | swim | 58x26 | Commercial luxury black cod |
| sp24 | *Malacosteus niger* | Stoplight loosejaw / Cá hàm rời | swim | 58x20 | Floorless jaw, red/green photophores |
| sp25 | *Amblyraja radiata* | Thorny skate / Cá đuối gai bức xạ | crawl | 52x14 | Thorny rajid skate |
| sp26 | *Hesiocaeca methanicola* | Methane ice worm / Giun băng cháy | crawl | 30x10 | Pink bristle worm living in seep gas-hydrate ice (replaces the giant isopod, already in uc) |
| sp27 | *Kiwa puravida* | Yeti crab / Cua yeti suối lạnh | crawl | 30x16 | Chemosynthetic porcelain crab, waving golden claw setae |
| sp28 | *Bathypterois grallator* | Tripodfish / Cá kiềng ba chân | crawl | 44x22 | Stands on 3 long fin rays on the mud, facing the current |
| sp29 | *Colossendeis colossea* | Giant sea spider / Nhện biển khổng lồ | crawl | 38x22 | Colossal pycnogonid, gothic arch stilt legs, downward proboscis |
| sp30 | *Strongylocentrotus fragilis* | Fragile pink urchin / Cầu gai hồng | crawl | 24x16 | Flattened pink urchin with short spines, abundant at Pacific seeps |
| sp31 | *Microstomus pacificus* | Dover sole / Cá bơn Dover | crawl | 48x12 | Commercial brown flatfish resting on seep mud |
| sp32 | *Hoplostethus atlanticus* | Orange roughy / Cá cam tầng sâu | swim | 40x28 | Commercial deep-slope fish, brick orange, bony cavernous head |
| sp33 | *Macropinna microstoma* | Barreleye fish / Cá mắt thùng | swim | 42x18 | Transparent fluid cranial dome, emerald tubular upward eyes |
| sp34 | *Sebastolobus alascanus* | Shortspine thornyhead / Cá mú gai ngắn | swim | 46x20 | Red rockfish common at Pacific seeps, spiny head ridges |
| sp35 | *Eptatretus deani* | Black hagfish / Cá mút đá đen | swim | 56x12 | Seep scavenger, eel-like slime body, barbels |
| sp36 | *Melanocetus johnsonii* | Humpback anglerfish / Cá lồng đèn gù | swim | 36x28 | Black globe body, glowing lure on the head, fangs (jaw exception) |
| sp37 | *Eurypharynx pelecanoides* | Pelican eel / Chình bồ nông | swim | 74x16 | Giant scoop lower jaw, 74px whiplike tail, caudal red photophore |
| sp38 | *Anoplogaster cornuta* | Fangtooth / Cá răng kiếm nanh quỷ | swim | 42x20 | Sculptured skull (40% body), colossal fangs fitting cranial sockets |
| sp39 | *Chauliodus sloani* | Viperfish / Cá rắn biển sâu Viper | swim | 60x22 | Needle fangs over snout, arching dorsal whip lure with cyan bulb |
| sp40 | *Idiacanthus antrostomus* | Pacific blackdragon / Rồng đen Thái Bình Dương | swim | 58x18 | Serpentine black ribbon, photophore rows, chin barbel lure bulb |
| sp41 | *Polycheles typhlops* | Blind lobster / Tôm hùm mù | crawl | 46x16 | Flat deep-sea lobster, reduced eyes, long slender claws (added 26 Nov, roster 41) |


## Reserve list (danh sách dự bị — Khoi, 26 Nov 2026)
These five are taken OUT of the active roster until their creature classes exist (the game has only `swimmer`, `crawler`,
`crab_scurrier` and `sessile_base` in `scenes/creatures/_shared/`: no jellyfish, cephalopod-swimmer or holothurian class yet).
They come back once those classes are made; their slots (sp28, sp32, sp34, sp35, sp36) now hold replacement species (Khoi's
picks, 26 Nov): tripodfish, orange roughy, shortspine thornyhead, black hagfish, humpback anglerfish.  The three sessile species
(mussel, anemone, clam) followed later the same day; their slots hold the sea pig, fragile pink urchin and Dover sole, and the blind
lobster was added as sp41.  The giant isopod (sp26, already in uc) was replaced by the methane ice worm.
The old generator sheets stay in `_gen/out_sp/` for reference.

| Was | Species | Common name | Gait / size | Needs class |
| :--- | :--- | :--- | :---: | :--- |
| sp28 | *Enypniastes eximia* | Swimming sea cucumber | crawl/swim 36x20 | holothurian (crawl + veil swim) |
| sp32 | *Grimpoteuthis bathypheles* | Dumbo octopus | swim 32x24 | cephalopod swimmer (fin flap + web pulse) |
| sp34 | *Tiburonia granrojo* | Big red jellyfish | swim 26x32 | jellyfish (bell pulse, vertical drift) |
| sp35 | *Cranchia scabra* | Glass squid | swim 36x18 | cephalopod swimmer (jet, arms trailing) |
| sp36 | *Histioteuthis bonnellii* | Jewel squid | swim 42x20 | cephalopod swimmer (jet, arms trailing) |
| — | *Lamellibrachia luymesi* | Seep tubeworm (proposed, not yet in the roster) | sessile | sessile (`sessile_base.gd` is fully commented out) |
| sp02 | *Bathymodiolus childressi* | Cold seep mussel | sessile 36x14 | sessile |
| sp30 | *Actinoscyphia aurelia* | Venus flytrap anemone | sessile 24x20 | sessile |
| sp31 | *Abyssogena phaseoliformis* | Giant chemosynthetic clam | sessile 30x14 | sessile |

---

## Batch 3 (sp26–sp40): 15 Deep-Sea & Cold Seep Species

### 1. Selection Criteria Rationale
All 15 proposed and approved species strictly satisfy the project's criteria for creature admission:
1. **Public Aquarium Value**:
   - Featured in major deep-sea exhibitions worldwide: Monterey Bay Aquarium (*Into the Deep* exhibit: *Macropinna*, *Tiburonia*, *Bathynomus*, *Enypniastes*), Okinawa Churaumi Aquarium (*Bathynomus giganteus*, deep cephalopods), Toba Aquarium (*Bathynomus* live feeding displays).
2. **Commercial / Culinary Value**:
   - *Bathynomus giganteus* (high-end culinary delicacy in Taiwan and Japan, "giant isopod ramen/steamed isopod").
   - *Abyssogena phaseoliformis* (model bivalve for deep-sea chemosynthesis and biotechnology research).
3. **Natural Aesthetic Wonder**:
   - Iconic deep-sea marvels with extreme biological adaptations: *Macropinna microstoma* (transparent liquid dome with green rotating eyes), *Eurypharynx pelecanoides* (enormous pouch jaws and whiplike tail), *Anoplogaster cornuta* (largest teeth proportional to body size in the animal kingdom), *Kiwa puravida* (farms symbiotic sulfur bacteria on its claw setae by "dancing"), *Enypniastes eximia* (translucent pelagic sea cucumber nicknamed the "headless chicken monster"), *Colossendeis colossea* (30cm leg span with gut extensions running into legs).
4. **Endemic & Non-Overlapping**:
   - Every single species is endemic or characteristic of methane seeps, hydrothermal perimeters, and the bathypelagic/abyssopelagic zones (500m to 3,000m+ depth).
   - Zero silhouette, colour, or animation overlap with existing species in the Cold Seep biome or across the game.

---

### 2. Solid-Volume Pixel Art Methodology
Earlier generator modules built bodies by stacking segmented rectangular polygons (`part(cap(...))`), resulting in fractured silhouettes, internal gaps (e.g., 7px holes in the back of the isopod), and disconnected limbs.

In `.agents/tools/creature_gen/seep3.py`, all 15 species were rewritten using **Solid-Volume Continuous Geometry**:
- **Continuous Outer Boundary Polygons**: Each organism's core body mass is generated from unified boundary functions `(top_fn, bot_fn)` rasterized with integer scanlines, guaranteeing a 100% solid, gapless, watertight mask.
- **Natural Anatomical Grooves**: Segmentations (such as isopod pereonites, crab carapaces, clam growth rings, and fish cranial bones) are engraved as soft relative tone drops (`-1` lightness step) rather than harsh black borders or blank spaces.
- **Strict Benthic Contact**: Every crawling species sits precisely flush with the tank substrate at `y = H - 1` (frame height minus one) across all 4 animation frames, preventing any floating or clipping.
- **Translucent Biological Elements**: Gelatinous membranes, glass squid balloon mantles, barrel-eye liquid domes, and sea spider stilt legs use controlled alpha blending with high-contrast glowing elements (bioluminescent photophores, emerald lenses, red gut loops).

---

### 3. Detailed Crosscheck & Biological Analysis (sp26 to sp40)

#### sp26 — *Bathynomus giganteus* (Giant isopod / Bọ biển khổng lồ)
- **Real Anatomy**: Oval armored pillbug dome, 7 pereonite segments with subtle posterior pointing edges, large triangular compound eyes reflecting pale lilac, pleon tail fan (uropods and telson) with marginal spikes.
- **Sprite**: 38x14 crawl, solid lavender-grey armor (`#8e8aa0`), soft segmental grooves, bright lilac eye (`#a494d4`), 7 pairs of articulated crawling pereopods with 100% floor contact at `y = 13`.
- **Motion**: Slow deliberate benthic crawl; rhythmic pleopod paddling under the abdomen; legs stepping in alternating metachronal waves.

#### sp27 — *Kiwa puravida* (Yeti crab / Cua yeti suối lạnh)
- **Real Anatomy**: Teardrop porcelain-white carapace with acute rostrum; extraordinarily elongated, robust chelipeds covered in dense golden setae that culture symbiotic sulfur-oxidizing bacteria; reduced vestigial eyes.
- **Sprite**: 30x16 crawl, porcelain-white carapace (`#e8ecf0`) with subtle midline groove, pale lemon-gold bacterial bristled chelipeds (`#c8a850`), 3 pairs of walking legs contacting substrate at `y = 15`.
- **Motion**: Characteristic rhythmic waving ("dancing") of bristled chelipeds in cold seep methane plumes to bathe symbiotic epibionts in fresh sulfide/methane; walking legs rhythmically shifting.

#### sp28 — *Enypniastes eximia* (Swimming sea cucumber / Hải sâm bơi quái gà)
- **Real Anatomy**: Translucent gelatinous wine-red/ruby body; prominent webbed anterior collar of 12 fused podia forming a billowing swimming veil; internal U-shaped sediment-filled gut loop clearly visible through body wall; pairs of posterior stabilizing podia.
- **Sprite**: 36x20 crawl/benthopelagic, translucent deep wine-red body (`#641c2c`), visible coiled golden-ochre gut loop inside (`#94642c`), 4-frame billowing anterior umbrella veil contracting and expanding; posterior podia touching bottom at `y = 19`.
- **Motion**: Alternates between gentle bottom crawling/foraging and pulsatile swimming upward into the water column via its collar veil.

#### sp29 — *Colossendeis colossea* (Giant sea spider / Nhện biển khổng lồ)
- **Real Anatomy**: Extremely reduced, compact cylindrical trunk; elongated bulbous downward-directed feeding proboscis; 8 colossal, spindly 8-jointed legs spanning over 30 cm; vital organs and gonads extend deep inside the walking legs.
- **Sprite**: 38x22 crawl, compact ochre-amber body with downward proboscis (`#b87430`), 8 towering gothic-arch walking legs rising to knee vertices at `y = 4` and grounding firmly at `y = 21`.
- **Motion**: High-stepping slow stilt crawl across fine methane mud, knees flexing gracefully with minimal trunk displacement.

#### sp30 — *Actinoscyphia aurelia* (Venus flytrap anemone / Hải quỳ bẫy kẹp)
- **Real Anatomy**: Massive cylindrical column attached firmly to hard authigenic carbonate slabs; concave oral disc bivalved into two distinct semicircular lobes lined with tentacles; orients disc perpendicular to ambient bottom currents to capture suspended organic matter.
- **Sprite**: 24x20 crawl/sessile, dark carbonate rock slab anchor (`#28383c`), stout fleshy columnar stalk, bivalved cupped tentacles in cream-peach (`#e8b090`) with rhythmic pulsing flared edges; base grounded at `y = 19`.
- **Motion**: Subtle rhythmic pulsation and flare of the cupped marginal tentacles, catching currents rising from methane seeps.

#### sp31 — *Abyssogena phaseoliformis* (Giant chemosynthetic clam / Nghêu suối mê-tan khổng lồ)
- **Real Anatomy**: Heavy, elongated bean-shaped bivalve reaching up to 30 cm in length; thick chalky-white to pale yellowish shell with concentric growth rings; fleshy mantle; muscular vermilion-red foot rich in hemoglobin used to anchor and pump sulfide-rich porewater into its gills.
- **Sprite**: 30x14 crawl, heavy chalk-white curved bean shell (`#d0d8dc`) resting half-buried in dark seep sediment mound, thick bright scarlet hemoglobin foot (`#c82020`) extending downward into the substrate at `y = 13`.
- **Motion**: Shell slightly gapping and closing in respiratory cycles; vermilion muscular foot burrowing and pulsating in the sediment.

#### sp32 — *Grimpoteuthis bathypheles* (Dumbo octopus / Bạch tuộc tai Dumbo tầng sâu)
- **Real Anatomy**: Deep bathypelagic octopod with compact, rounded, domed bell mantle; velvety dark plum/violet pigmentation; pair of prominent ear-like paddle fins positioned above large lateral eyes; extensive umbrella webbing uniting all 8 short arms with paired suckers and cirri.
- **Sprite**: 32x24 swim, velvety plum-purple domed mantle (`#5c2848`), prominent paddle ear fins flapping through 4 distinct vertical cycle angles, deep webbed parachute skirt undulating below.
- **Motion**: Effortless flapping of ear fins for primary propulsion, complemented by gentle parachute contractions of the webbed arm skirt.

#### sp33 — *Macropinna microstoma* (Barreleye fish / Cá mắt thùng đầu trong suốt)
- **Real Anatomy**: Dusky-grey to dark brown torpedo body with large silvery cycloid scales; entirely transparent, fluid-filled cranial dome covering the top and front of the head; pair of glowing emerald-green tubular eyes enclosed inside the shield pointing vertically upward; small mouth with tiny teeth; two dark nares on snout looking superficially like eyes.
- **Sprite**: 42x18 swim, dark dusky body, translucent cyan-tinted fluid dome (`#286470`) with soft highlight reflection, 2 bright emerald-green tubular eyes (`#00e884`) with glowing cyan lenses inside the skull, dark snout nares, broad translucent pectoral fins.
- **Motion**: Motionless hovering in the water column using broad pectorals; slow sculling forward; eyes gazing perpetually upward to silhouette prey against downwelling faint pelagic light.

#### sp34 — *Tiburonia granrojo* (Big red jellyfish / Sứa đỏ khổng lồ)
- **Real Anatomy**: Robust, hemispherical bell reaching over 1 meter across; entirely deep dark reddish-brown/bordeaux coloration; completely lacks marginal stinging tentacles; possesses 4 to 7 thick, fleshy, velvety oral arms used to trap food.
- **Sprite**: 26x32 swim, deep bordeaux hemispherical bell (`#441220`) with 4-phase expanding and contracting pulsation; 4 thick velvety oral arms trailing below and swaying fluidly in the wake.
- **Motion**: Slow, majestic bell contractions propelling the massive medusa through the bathypelagic gloom.

#### sp35 — *Cranchia scabra* (Glass squid / Mực thủy tinh đốm sần)
- **Real Anatomy**: Nearly spherical balloon-like mantle studded with numerous multi-pointed cartilaginous tubercles; entirely transparent body wall; prominent golden-amber spindle-shaped digestive gland (liver) held vertically in the center; compact head with protruding eyes bearing 14 photophores each; short arms held recurved over head like a cockatoo crest.
- **Sprite**: 36x18 swim, clear glass balloon mantle (`#3c6070`) with subtle outer rim and surface dots, glowing amber-gold central digestive cigar (`#b88428`), cockatoo crest arms curved back over head.
- **Motion**: Slow drifting and hovering with rapid paddle fin fluttering; ink sac and liver orientation kept strictly vertical despite body tilt.

#### sp36 — *Histioteuthis bonnellii* (Jewel squid / Mực ngọc mắt lệch)
- **Real Anatomy**: Conical, deep ruby-red to violet mantle covered in hundreds of complex compound photophores (producing bioluminescent counter-illumination); pronounced ocular asymmetry: left eye is enormous, semi-tubular and green (specialized for silhouettes), while right eye is small, normal and dark (detects flashing bioluminescence); broad webbed arms.
- **Sprite**: 42x20 swim, rich crimson mantle (`#881c2e`) with dotted cyan/gold photophores; distinct asymmetrical eyes (giant emerald-green left eye vs compact dark right eye); webbed trailing tentacles.
- **Motion**: Tilted swimming posture (head angled downward, left eye pointing up towards surface, right eye facing down); gentle undulation of broad rounded terminal fins.

#### sp37 — *Eurypharynx pelecanoides* (Pelican eel / Chình bồ nông)
- **Real Anatomy**: Minute cranium with tiny rudimentary eyes at the very tip of the snout; colossal, cavernous distensible lower jaw pouch connected to an elastic throat; tapering ribbon body extending into an ultra-long, whiplike caudal filament ending in a glowing red photophore organ.
- **Sprite**: 74x16 swim, tiny head with snout eye (`#c8d8e8`), massive scoop lower jaw pouch (`#181a24`), long 74px tapering ribbon tail undulating in a continuous sinusoidal wave, bright glowing red lure bulb (`#e02838`) at the caudal tip.
- **Motion**: Sinusoidal anguilliform swimming; whiplike caudal filament undulating actively while the luminous red tail tip is flashed as a bioluminescent lure to attract prey directly toward the cavernous jaws.

#### sp38 — *Anoplogaster cornuta* (Fangtooth / Cá răng kiếm nanh quỷ)
- **Real Anatomy**: Extremely deep, laterally compressed body; massive, heavily sculptured, pit-riddled skull comprising over 40% of total body length; cavernous mouth armed with colossal needle-sharp fangs; largest lower teeth are so long they fit into opposing deep sockets in the cranial roof beside the brain when jaws close; uniformly pitch-black/charcoal body.
- **Sprite**: 42x20 swim, sculptured charcoal head (`#181822`) with mucosal pits, cavernous gaping jaws with colossal white needle fangs (`#ffffff`) extending up beside the eye into cranial sockets, robust dorsal and anal fins, deep forked caudal fin.
- **Motion**: Active predatory swimming with stiff head carriage and rapid caudal fin beats, patrolling the bathyal zone for squid and fish.

#### sp39 — *Chauliodus sloani* (Viperfish / Cá rắn biển sâu Viper)
- **Real Anatomy**: Elongated, slender body encased in hexagonal patterned scales; ferocious jaws bearing enormous, transparent, needle-like curved fangs that cannot fit inside the mouth and curve upward over the snout and eyes; first dorsal fin ray modified into an extraordinarily elongated arching whip tipped with a glowing cyan bioluminescent lure (photophore); ventral photophore rows along flank.
- **Sprite**: 60x22 swim, slender iridescent dark slate body (`#1e2430`), lethal curved needle fangs projecting outside snout, long arching dorsal whip ray extending high over the head with glowing cyan bulb (`#38d8d0`), double ventral photophore rows.
- **Motion**: Stiff body swimming with flicking dorsal lure held poised directly in front of the fangs; rapid lunging bite mechanism.

#### sp40 — *Idiacanthus antrostomus* (Pacific blackdragon / Rồng đen Thái Bình Dương)
- **Real Anatomy**: Extremely elongated, eel-like serpentine body of uniform jet-black coloration; small head with cavernous mouth packed with sharp barbed teeth; long chin barbel ending in a branched luminous lure organ; double row of ventral bioluminescent photophores along the entire belly; long trailing dorsal and anal fins.
- **Sprite**: 58x18 swim, jet-black serpentine ribbon body (`#12161c`), double row of ventro-lateral cyan photophores, delicate chin barbel tipped with glowing yellow-cyan lure bulb (`#64e8d0`), undulating ribbon dorsal/anal fins.
- **Motion**: Full-body serpentine anguilliform swimming with undulating ripples traveling rearward down the body; chin barbel swaying enticingly beneath the jaws.

---

## Visual Reference & Crosscheck Documentation
- **Interactive Biological Reference HTML**:  
  [`Claude outputs/divin_ref/cold_seep_ref.html`](../../../Claude%20outputs/divin_ref/cold_seep_ref.html)  
  *(Features side-by-side real specimen photos from NOAA/MBARI, live 4-frame CSS animated sprites at 4x scale, and comparative anatomical notes).*
- **High-Resolution Visual Comparison Boards**:
  - Full 15-Species Before vs After Redesign: [`Claude outputs/sp_15_species_before_vs_after.png`](../../../Claude%20outputs/sp_15_species_before_vs_after.png)
  - In-Situ Tank Water Render: [`Claude outputs/sp_all_15_refined_in_situ.png`](../../../Claude%20outputs/sp_all_15_refined_in_situ.png)
  - Crawlers Board: [`Claude outputs/sp_crosscheck_board_crawlers.png`](../../../Claude%20outputs/sp_crosscheck_board_crawlers.png)
  - Pelagics Board: [`Claude outputs/sp_crosscheck_board_pelagics.png`](../../../Claude%20outputs/sp_crosscheck_board_pelagics.png)
  - Monsters Board: [`Claude outputs/sp_crosscheck_board_monsters.png`](../../../Claude%20outputs/sp_crosscheck_board_monsters.png)

## Patch 29 Nov 2026
- Fin audit / patch sheets replaced (fincheck.py, data/fin_patches.json, install_patch_2911.py): fangtooth.
