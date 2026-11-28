---
description: The single process for generator-made creatures - creating a new biome's creatures, adding or replacing a species, fixing wrong sheets, restyling a whole biome - through stage 1 design (v3: colour fitted to the water, one memorable set per species, gaits) and stage 2 reference match (v4: shading, texture, fins and fin motion measured against ac / bw / pf and auto-tuned per species), with Khoi's review rules, commands, acceptance numbers and pitfalls.
trigger: "When creating creatures for a biome that has none, adding or replacing a species, fixing a creature sheet that looks wrong (shape, colour, shading, fins, motion, size, scene), or regenerating / restyling / re-shading a generator-made biome (cs, fs, ms, bb, by, cw, uc, sp); when Khoi says sprites look flat / glossy / too smooth / unlike ac-bw-pf; or when continuing that work."
---

# Creature workflow (generator-made biomes)

This is the only process document for creature sheets made by `.agents/tools/creature_gen` - new biomes, new species,
fixes and restyles (new biomes are made with the generator too); other files hold facts, not process:
`.agents/rules/pixel_art_guidelines.md` (sheet layout, base style, per-biome art direction), `.agents/tools/creature_gen/README.md`
(every script and the species API), and each biome's `assets/creatures/<cat>/<biome>/README_creatures.md` (its water, colour
families, gaits, species sets and what was done to it). When the process changes, change it here and keep those files pointing here.

Every path below uses the same two stages. Their names match the code and the biome READMEs: **stage 1 = design, "v3"
style** (`STYLE=v3`, species modules, families in `pal.py`, gaits in `gait.py`) and **stage 2 = "v4" pass** (`creature_gen/v4/`,
settings in `v4/params/<pre>.json`). v1 / v2 are the earlier styles still found in the v1 biomes and the READMEs' history notes.

## Status
| Biome | Prefix | Modules | Water L (avg) | Stage 1 (v3) | Stage 2 (v4) |
|---|---|---|---|---|---|
| clear spring | `cs` | (`sp1-4` retired) | 0.52 after the Nov 2026 water change | - | **hand-drawn since Nov 2026** - not made by the generator any more; see `.agents/rules/creature_handdraw.md` |
| forest stream | `fs` | (generator retired) | 0.53 after the Nov 2026 water change | - | **hand-drawn since Nov 2026** (see `creature_handdraw.md`); generator history: |
| (fs history) | `fs` | `fs1-3` | 0.68 (green) | redesigned Nov 2026 | all 40 redesigned & installed Nov 2026: unique custom silhouettes (`P`) per species (no shared templates MIN/DART/CHUB/SUCK/DEEP/PERC/CAT), clean cel-shading (`PILOT_DITH=0.0`), natural body lightness ($L \approx 0.50-0.85$), sel-out ($0.28-0.38$), warm leaf-sun catchlights and crawl2 biological crawlers (`v4/params/fs.json`) |
| marsh swamp | `ms` | (fish: hand-drawn) | 0.42 | - | **fish hand-drawn since Nov 2026** (see `creature_handdraw.md`); bottom fish / tadpole / non-fish still from the generator: |
| (ms generator) | `ms` | `ms1-3` | 0.42 (dark olive) | done (`6d8e370`, incl. the v2 fins / gaits) | all 40 installed 31 Oct 2026 (`v4/params/ms.json`): 30 swimmers + 3 bottom fish by the reference fit straight from stage 1 (+ `PILOT_OLFLOOR`), 7 part-built / kept-drawing animals with `PILOT_PARTFLOOR`; non-fish animals redrawn in `crawl2.py` from photos (31 Oct 2026) |
| billabong | `bb` | (generator retired) | 0.39 | - | **hand-drawn since Nov 2026** (remake v3, `remake_v3_bb*.py`; see `creature_handdraw.md`) |
| bayou | `by` | (generator retired) | 0.36 | - | **hand-drawn since Nov 2026** (remake v3, `remake_v3_by*.py`; see `creature_handdraw.md`) |
| cold water | `cw` | (generator retired) | 0.36 | - | **hand-drawn since Nov 2026** (remake v3, `remake_v3_cw*.py`; see `creature_handdraw.md`) |
| underwater cave | `uc` | (generator retired) | 0.21 | - | **hand-drawn since Nov 2026** (remake v3, `remake_v3_uc*.py`; see `creature_handdraw.md`) |
| cold seep | `sp` | (generator retired) | 0.19 (dark teal) | - | **hand-drawn since Nov 2026** (remake v3, `remake_v3_sp*.py`, 41 species; see `creature_handdraw.md`) |

`pf`, `bw`, `ac` are the accepted references, drawn by hand - never restyle them (their hand process is in
`blackwater/README_creatures.md`). Every other biome has no creatures yet and is made with path A.

## Working agreements (Khoi)
- Talk to Khoi in Vietnamese (short; numbers with their reference range; say plainly what is still off and what was a
  deliberate choice); repo docs and code comments are English.
- Work in batches of 10-16 species (one module at a time). For every batch send the previews, a short table of each species' set
  and the metrics, then **wait for "ok"** before the next batch. Nothing is installed before every batch of the biome is approved.
- Fix what Khoi points out by re-rendering, not by arguing; when a request has more than one reasonable reading, ask once
  (e.g. brightness level of the colour fit: Khoi picked "C", lighter fish, for cs).
- **Look at real photos of the species before designing or fixing it** (Khoi, 31 Oct 2026). The photos are for the species'
  traits, not its real size: body shape (depth vs length, head vs neck, tail length), where the eye sits, colour and pattern,
  the parts that make the species (gills, crest, skin folds, fins). Sprite size follows the size hierarchy in
  `pixel_art_guidelines.md` 1, so a giant species still fits a game frame (Khoi: "chỉ cần thể hiện được đặc điểm của loài, không
  cần đúng kích thước thực tế"). Write what you saw in the species' `# set (photos):` comment and check the sprite's shape
  against it - the first cute axolotl was twice as deep as a real one, which hid what an axolotl looks like. The workspace shell cannot download images: open an image search (Bing
  Images) in the built-in browser and look at the screenshots (decline optional cookies).
- The non-fish animals of cs / fs / ms (crayfish, crabs, snails, turtles, salamanders, newts) were redrawn on 31 Oct 2026 at Khoi's
  request, the earlier kept drawings included (`crawl2.py`). Other biomes' kept drawings (siren, amphiuma) stay kept until asked.
- No horizontal mouth line on any creature.
- For the non-fish animals Khoi wants them true to the photos and a little cute, inside `pixel_art_guidelines.md`; they have no
  reference sprites to match (31 Oct 2026).
- Commits: conventional type, e.g. `style(creatures): redraw <biome> creatures for smoothness and water fit`, body = what
  changed; **no `Co-Authored-By` / `Claude-Session` trailers**; only the biome's `assets/creatures/<cat>/<biome>` and
  `scenes/creatures/<cat>/<biome>` folders; **never push**. Since ms Khoi runs the final check and the commit himself - finish
  with the install and README and hand over the commit message, unless he asks you to commit.
- Reviews show every species with a code (`CS01`.. in module order, `v4/review.py` writes `codes.txt`); Khoi answers by code.
  Fix only what he names, show before / after next to the same-shape neighbours, and do not install before his "ok".

## Pick the path
| Task | Path |
|---|---|
| A biome with no creatures yet (empty `assets/creatures/<cat>/<biome>/`; the list is `pixel_art_guidelines.md` 3.5) | **A. New biome** |
| One or a few new or replacement species in a biome that has creatures | **B. New species** |
| Sheets that look wrong (Khoi names species or codes, or an audit finds errors) | **C. Fix** |
| A whole biome on an older look (v1: bb, by, cw, uc; or stage 1 done, stage 2 not) | **D. Restyle**: stage 1 from step 0, install, stage 2 |
| `pf`, `bw`, `ac` | references: never restyle; only a defect Khoi names, by hand (C) |

### A. New biome
1. **Roster first, approved by Khoi.** Research the real fauna of the habitat (region, water type, depth range) and propose
   about 40 species: 25-30 swimmers and 10-15 crawlers / bottom animals; small, medium and large frames (`pixel_art_guidelines.md`
   1); every water band used (surface, mid, low, floor); varied body shapes.
   
   **Species Selection Criteria (Mandatory 4-Condition Filter):**
   Every proposed species for a new biome, roster expansion, or replacement MUST pass the 3 value pillars and the uniqueness condition:
   - **Aquarium value**: Kept in home aquaria or exhibited in major public oceanariums / deep-sea aquaria (e.g. Monterey Bay Aquarium, Okinawa Churaumi, Toba).
   - **OR Commercial value**: High-value commercial fishery, culinary, or aquaculture species (prized table fish, commercial prawns, crabs, molluscs).
   - **OR Natural aesthetic wonder**: Iconic, striking, or fascinating natural morphology and visual charisma (even if strictly non-commercial or protected).
   - **AND (Mandatory) Endemic & Non-overlapping**: Authentic to the biome's ecological habitat; zero silhouette or functional overlap with other species in the biome or project ("anti-na ná nhau").

   One row per species in proposal: name, swim / crawl, band, which selection criteria it meets, and one line of real anatomy and markings. Wait for "ok" (he may swap species) before writing code.
2. **Register the biome** in `creature_gen/biomes.py` (one `GEN` entry: category, folder, modules, water hue and lightness,
   preview colour) - every script (build, install, README, study, v4) reads it. The prefix and folder are fixed by
   `scenes/aquarium/<pre>_aquarium.tscn` and `assets/environments/<cat>/<biome>/`; enter a rough water value first (the study
   scripts need the entry to find the backgrounds) and replace it with the `study/bgfit.py` measurement in stage 1 step 1.
   Its colour data then goes in `pal.py` and its gaits in `gait.py` (generator README, "Adding a biome").
3. **Stage 1 from step 1** (no baseline: nothing is installed). Modules `<pre>1.py`, `<pre>2.py`, .. one per batch of 10-16
   species, built like `fs1.py`: `import pal; pal.use("<pre>")`, `ALL` (order = review codes), one function per species whose first
   comment is `# set:`, `SCENE` per species (`band`, `speed`, `fps`, `crowd`; crawlers their own keys). Batches and "ok" as usual.
4. **Install** (stage 1 step 5): sheets, `.aseprite`, scenes, `.import` files.
5. **Aquarium.** No tool fills it: add the species to `scenes/aquarium/<pre>_aquarium.tscn` under `Creatures` the way
   `cs_aquarium.tscn` does (one `ext_resource` per species scene; 1-3 instances each - small schooling fish 3, big fish 1 - placed
   inside the species' band, crawlers on the floor) and open it in Godot to look at the tank.
6. **Docs.** `assets/creatures/<cat>/<biome>/README_creatures.md` from the cs / fs / ms template (look, roster, water and colour
   families, rendering, sheets, gaits, species notes, scenes); `readme_sets.py` only refreshes rows that already exist. Add the
   biome to the Status table here and move it from 3.5 to the 3.4 table in `pixel_art_guidelines.md`.
7. **Stage 2** on the installed swimmers, as for any biome.

The commit also takes `scenes/aquarium/<pre>_aquarium.tscn`.

### B. New or replacement species in a biome that has creatures
1. **Selection & validation against the 4 criteria first**: Ensure the candidate satisfies aquarium value, commercial worth, or natural aesthetic wonder, AND is authentic/endemic to the habitat without repeating another species' profile ("anti-na ná nhau"). Check real anatomy and markings against existing species notes table. For a replacement Khoi names the species that goes or approves the cull.
2. Write it in the module of its size / band (`# set:`, family keys, `ALL`, `SCENE`) and add its gait to `gait.py`.
3. Pilot only that species (`PRE=<pre> python3 v3pilot.py <mod> <folder> <name>`), run `check.py`, look at it with
   `sceneband.py` / `pxview.py` next to its same-shape neighbours, send it, wait for "ok".
4. Biome with v4 settings: `tune.py <pre> body <name>`, `tune.py <pre> fins <name>`, `review.py ... --names <name>`, "ok", then
   `export_params.py <pre> <name>` (merges into the params file). Review codes follow `ALL`, so a new species shifts the codes
   after it - say so in the review.
5. Build (`build.py <module>`; a swimmer of a biome with v4 settings then `v4/build_v4.py <pre> <name>` over it), install that
   species only (`install.py <module> <name>`), `mkimport.py`, add its rows to the README roster and species
   notes, run `readme_sets.py`, add it to the aquarium scene.
6. Replacement: remove the old species everywhere - function, `ALL`, `SCENE`, gait entry, params entry, sheet / `.aseprite` /
   `.import`, scene, aquarium instances, README rows (`grep` its name over the repo).

### C. Fix wrong sheets
Start from what Khoi names (species codes or names) or what `creature_audit.py` / `check.py` report. Generator-made sheets are
fixed in their code, never by editing the PNG (the next build would undo it). Find where the problem lives:
| Problem | Fixed in |
|---|---|
| frame size, A = C, edge or floor contact, specks | the species code (tilt, fin sizes) / `tidy.py`; `check.py` confirms |
| anatomy, markings, the species' set | the species function: correct the `# set:` line from the real animal first, then the code |
| colours, fit to the water | the species' band keys / family; a family change in `pal.py` moves every species that uses it - re-check them |
| which fins move, beat | the species' `gait.py` entry (profile, overrides, fps) |
| speed, swim band, crowding | `SCENE` in the module (`install.py` rewrites the scene) |
| shading, texture, fins, fin motion (biomes with v4 settings) | `OV_<name>` + `tune.py` for that species, then `export_params.py <pre> <name>` |
| how many in the tank, where | `scenes/aquarium/<pre>_aquarium.tscn` |

Then pilot that species only, show before / after next to its same-shape neighbours and the refs, wait for "ok", build (as in B5),
install that species only (`install.py <module> <name>`), run `readme_sets.py` if its set or size changed, hand over the commit message.
- v1 biomes (bb, by, cw, uc): build with `STYLE` unset so the species keeps the biome's v1 look; five sheets do not reproduce
  (generator README, "Known differences") - leave those unless the fix is for them.
- `pf`, `bw`, `ac` (hand-drawn references): fix only the defect Khoi names, by hand in the species' `.aseprite`, then re-export
  the sheet; change nothing else (hand process: `blackwater/README_creatures.md`).

## Stage 1 - design (v3): one set per species
Used by A (from step 1), B, D and colour / set fixes in C. "Why" records what the v1 / v2 looks got wrong.

### Why (what the first two styles got wrong)
1. Bodies read as stacked horizontal stripes (three colour bands each with its own tone ramp, 1 px highlight lines, thin
   markings; 2.5 light/dark reversals per column vs 2.0 in bw; ~50 colours per sprite vs 28) and silhouettes had uneven stair runs
   (9-13% of contour steps vs 0% in bw).
2. Fine repeats everywhere: 1 px checker scale rows, checker fin bands, barcode bars, random spot grids.
3. Colours ignored the water. cs/fs fish sat in yellow-olive / ochre - neither the water's hue family nor its complement - so they
   looked pasted on (fs: 45% of fish pixels in that band); ms fish sat at the water's own lightness, hue and 0.8 of its chroma, so
   they melted into it.
4. Many species of a biome shared one template; in bw every species is its own set of body shape + fins + barbels / filaments +
   pattern + colour. Khoi: "mỗi loài ở BW lại là một bộ texture ... rất độc đáo".

### Colour, value, and rendering (reference method & Nov 2026 redesign)
Measured on all 90 ac / bw / pf swimmers (study in `v4/lib/refprofile.py`; verified during the Nov 2026 CS redesign). This completely replaces the earlier "v3 colour theory" (bodies bracketing the water, a banned 45-110 deg hue band, bodies at half the water's chroma): those rules were invented, not taken from the references, and made cs / fs fish dark, muddy and monotone.
- **Body lightness belongs to the fish, not to the water.** Reference bodies sit at a median L of about 0.54-0.58 in every biome (natural range L 0.50-0.75, highlights reaching 0.85-0.90). Fish separate from the water by a soft, body-coloured outline, by chroma and by hue - not by being darker than bright water. Banning warm hues (yellows, ambers, golds, corals) turns fish into drab grey-teal blobs.
- **One mass, fins only (Khoi, coral reef 27 Nov 2026).** Fins that carry the body's colour or pattern join the body with no seam outline, and the animation moves only fins / limbs / antennae, never the body pixels. See `creature_handdraw.md` ("Khoi's rules from the coral reef").
- **Clean Cel-Shading over Micro-Dithering (`PILOT_DITH = 0.0`)**: In generator-rendered biomes, micro-dithering (2px alternating checkerboards, `PILOT_DITH > 0.4`) degrades sprites at 1:1 scale into muddy, noisy salt-and-pepper grain that ruins cel-shading volumes. Use `PILOT_DITH = 0.0` to produce clean, solid, banded cel-shading clusters (4-15px chunks) with smooth tonal transitions matching BW and PF reference quality.
- **Selective Outlining (Sel-out)**: Outline luminance should sit in a readable range (OKLab L 0.28-0.38) tinted toward the body and ambient water hue (e.g. `#103436` for spring water). Avoid pitch-black outlines (`OLFLOOR = 0.16`), which turn creatures into cut-out stickers over light sand/water backgrounds. Top edges along the dorsal contour receive a lit highlight to catch overhead tank lighting.
- **Anti-Homogenization & Biological Profiles**: Every species must define its own anatomical profile (`P = [...]`), never reusing generic archetypes like `MINNOW`, `TETRA`, or `DEEP`. Shared templates make a biome look repetitive and clone-like ("na ná nhau"). Every profile must be grounded in biological references (head slope, mouth posture, dorsal/pelvic fin insertions, peduncle depth, tail fork geometry).
- **Value layout over the body**: a light band across the upper-middle flank; the back row about -0.1 under the body median (never the brightest); the belly rows about 0 to +0.1 (bellies are not dark); only the bottom row -0.2 to -0.3; head and tail ends a step darker. The per-species fit (`v4/fit_light.py`) matches each fish to the profile of its 3 nearest-shape reference fish at their own contrast, plus the top-to-bottom spread over the whole body and the darkening of the ends; the belly may not end darker than the body median.
- **Round volume**: value also falls toward the head and the tail at the same rows (refs: ends about -0.05 vs the middle, top-to-bottom spread about 0.11). A body lit only row by row reads as a flat cut-out and lets the outline and marks dominate ("thô") - `PILOT_ENDK`.
- **Regions keep their own local value**: a darker back, a mid-light flank, a light belly (`PILOT_REGDL`), instead of one value ladder shared by every region.
- **Natural local colour per species**, one dominant colour family over two thirds or more of the body (refs 66-83%). Any hue is allowed if it is the animal's own colour (pf keeps 24% of its pixels in yellow / orange on green water); muddy low-chroma yellow-olive is what reads badly, not the hue.
- **Darks**: the darkest colours are dark shades of a hue (L about 0.15-0.25), few pixels; no near-black stripes or outlines (`PILOT_DARKMAP`). Dark species exist in the refs (black molly, black ghost knifefish: body L 0.22-0.24), but no ref has an outline pixel below L 0.15: an outline next to a black mark is still a dark shade (`PILOT_OLFLOOR`, 0.28-0.38 for clean water; 0.16 only for dark water ms).
- **Fins** carry the body's own hue and sit lighter than the body like the nearest refs' fins (ac +0.12, bw +0.09, pf +0.03), with clean margins: no one-pixel spikes or ragged tips (`PILOT_FINCLEAN`), never grey ghost shapes or murky smudges over the water. Spiky, dull fins were the main reason cs first read "gai góc" next to ac / bw / pf.
- **Marks look hand-placed**: large bars and blotches wobble a little in edge and rhythm (`PILOT_MARKJIT`, ~0.7 px) instead of ruler-straight, evenly spaced shapes; spots under ~16 px, dashes, scute rows, 1-2 px lines and rings keep their exact shape.
- **Proportions**: minnow-type bodies at aspect about 2.5-2.8 like the references, a little deeper than nature.
- Colour families in `pal.py` (`FAM_*`) remain as named colour sets for the species code; the water-band gap and hue steer are off in the reference method (`PILOT_FIT=ref`).

### Steps
0. **Baseline** (restyle only). `study/tankshot.py <pre> - <pre>_before.png`, `harmony.py <pre>`, `bgfit.py <pre>` (also `KIND=crawl`),
   `jag.py <pre>`; compare with bw / ac / pf (`harmony.py bw` etc.). Write down what is wrong in their terms (lightness, hue band,
   chroma, sameness).
1. **Water analysis + families.** Write `study/<pre>_spec.json` (copy `ms_spec.json`; set `water_hue`, the 6 L tones, families as
   `[name, hue, [6 chromas], role]`), run `genpal.py`, look at the proposal image, adjust. Put the measured water (hue, L)
   in `biomes.py` (`pal.BG_L` reads it) and add `BIOMES_V3`, `FIT_V3`, `FAM_<PRE>`, `FAM_BY_BIOME` in `pal.py`.
2. **Gaits.** If the biome has no table in `gait.py`, add one (profiles: dart, tetra, cruise, power, killi, hover, sail, darter,
   cichlid, sunfish, stalker, gar, deep, catfish, sturgeon, ribbon, riffle, sucker, eel) - match how the real fish swims.
3. **Batch 1 (+ palette).** Write (new biome) or rewrite (restyle) the first module: every species gets a `# set:` comment and family keys. Build
   `PRE=<pre> python3 v3pilot.py <mod> out_<pre>_v3b1`, run `check.py`, `harmony.py <pre>:out_<pre>_v3b1`, `bgfit.py`, `jag.py`,
   and render `sceneband.py`, `pilotview.py`, `pxview.py` (crawlers: `floorscene.py`). Review the images yourself (checklist below),
   iterate, then send the palette proposal + batch previews + set table + metrics. Wait for "ok".
4. **Next batches** the same way (`out_<pre>_v3b2`, `..b3`). A family change made for a later batch must be re-checked on the
   approved batches and reported.
5. **Install** after the last "ok": `STYLE=v3 PRE=<pre> python3 build.py <mod> /tmp/p.png` for every module; compare the
   `_gen/out_<pre>` sheets with the approved pilot folders (must be identical); `install.py` per module; `mkimport.py
   assets/creatures/<cat>/<biome>`; grep the repo for old sheet names that changed size; review the scene diffs (frame size,
   gait fps).
6. **README** of the biome: hand-write the intro "Style v3" paragraph, "Water and colour families (v3)" (measurements, body value and
   colour relation, family table with uses, highlight / cast, signature accents, fins), "Rendering (v3)", "Sheets", "Swimming
   gait" (table from `gait.py`); then `PRE=<pre> python3 readme_sets.py <pre>` refreshes frame sizes and the species notes from the
   `# set:` comments. Use the cs / fs / ms READMEs as templates.
7. **Final check**: `creature_audit.py <cat>/<biome> --montage _audit/<pre>-v3.png`, `tankshot.py <pre> <old>,- <pre>_tank.png`
   (old sheets from `git archive HEAD`), metrics on the installed sheets.
8. **Commit message** (or commit, if asked) - see Working agreements.

### Non-fish animals (31 Oct 2026, cs / fs / ms; `crawl2.py`)
Measured on the 12 ref crawlers (ac / bw / pf snails, shrimps, crab, amphipods) the old part-built drawings were half as colourful
(chroma 0.034 vs 0.060), darker (L 0.37 vs 0.45), harsher (p5-p95 0.65 vs 0.55), barcode-segmented and spindly. The redraw:
- **Photos first** (Working agreements), then one design per species in `crawl2.py`, wired into the biome module at its end
  (`from crawl2 import ...`, the older definitions stay above for the record).
- **One rounded body mass lit from the upper front** (`PILOT_PARTV2`: light falls off in 2D from a light point per part,
  `lightp`, darker rim) - a ball or broad cone of a shell, a deep arched crayfish body, a domed crab, a turtle shell as one volume.
- **Natural colour**: `crawl2.ramp` (no water cast, no v3 chroma cap; darks a little redder, lights a little yellower). The v3
  `pal.ramp` mutes any hex to the water - do not use it for these animals. `PILOT_PARTV2C` (a colour pass over old v3 ramps)
  exists for drawings not redrawn yet.
- **Soft grooves**: segments, seams, spiral lines half a step darker (`PILOT_PARTV2` marks), never a light / dark barcode; near
  twins merged (`PILOT_PARTMERGE`, 0.018) to stay near the refs' ~28 colours.
- **Pale soft parts**: snail foot and head cream / pale grey with thin translucent tentacles; legs and antennae thin, lighter,
  the far ones translucent (`_translucent`).
- **Helpers**: `_cray` (crayfish), `_cone` (cone snails; shell low and angled back), `_salamander` (profiles `normal`, `flat` for
  hellbender / mudpuppy, `axo`, `cute`; tail fin, crest, gills, blush, belly band; legs bend at elbow / knee with three toes),
  `_ringed` (iris ring on turtle eyes), `PartSwimmer` in `parts.py` (a part-built swimmer with E SE SW W NW NE rows: the
  analytic parts are sampled on a rotated grid, no pixel rotation). Turtles reuse `sp4._turtle` with natural ramps.
- **Eyes** as in `pixel_art_guidelines.md` 2: catchlight directly over the pupil, an iris ring hugging it at the bottom-left.
  Bodies stay still (no tail wave); legs, claws, antennae, gills and the snail foot carry the motion.
- Review: now | new for all of them on a grey ground, plus a 7x page per group; Khoi judged the salamanders on looks ("đỡ kỳ
  cục", "dễ thương hơn") and on truth to photos - check both.

### CrabScurriers vs Crawlers (Nov 2026; true crabs & frontal crustaceans)
True crabs (Brachyura) and frontally viewed crustaceans use the specialized `CrabScurrier` architecture (`game/creatures/crab_scurrier.gd` and `scenes/creatures/_shared/crab_scurrier_base.tscn`) rather than generic `Crawler`:
- **Spritesheet layout (1 row for swimmers vs 2 rows for crawlers vs 3 rows for crabs)**:
  - **Swimmers**: 1 row (`move`), 4 frames per row. Pitch tilt towards destination target is computed dynamically in Godot at runtime via `sprite.rotation`, and left-facing directions are mirrored via `sprite.flip_h = not _facing_right`.
  - **Standard Crawlers**: 2 rows (`move`, `idle`), 4 frames per row. Left and Right locomotion are exact horizontal reflections, flipped dynamically in Godot via `sprite.flip_h = (_dir < 0)`.
  - **CrabScurriers**: 3 rows (`move`, `idle`, `wave`), 4 frames per row. True crabs face forward and scuttle sideways; movement is flipped via `sprite.flip_h = (_dir < 0)`, while `wave` resets `flip_h = false`.
- **Chela Waving Animation Design (`wave` row)**:
  - *Strict cheliped isolation*: Only chelipeds (claws: dactyl, propodus, carpus, merus) move during wave. Carapace, eyes, mouth, sternum, and walking legs must remain 100% stationary and anchored to the substrate floor (`y = H-1`).
  - *Complete claw pixel coverage*: Never leave orphaned claw pixels on the body. Include dense setae/velvety mitten hair (e.g. `ms_eriocheir_sinensis`) and basal merus joints.
  - *Morphology-based motion styles*:
    - Broad/heavy crabs: Rhythmic lateral flare and upward reach (A-B-C-B or neutral -> lift -> peak flare -> return).
    - Slender/spindly crabs (spider crabs like `uc_mediterranean_spider_crab` / *Inachidae*): **Compact vertical lift** (subtle 1-2 px upward reach, $dx \approx 0$). Never flare slender claws sideways into the walking legs.
- **Godot configuration**:
  - `bob_amount = 0.0` (crabs move flat on the substrate; zero vertical oscillation).
  - Scene instances `scenes/creatures/_shared/crab_scurrier_base.tscn`.
  - Configurable exports: `wave_chance` (0.30 - 0.50), `wave_time` (Vector2), `speed` (7 - 13 px/s).

### Designing a species (rules that came out of the reviews)
- **Unique biological profiles (`P`) per species**: Banning shared generic archetypes (`MINNOW`, `TETRA`, `DEEP`). Each species must define its own anatomical profile tuple `P = [...]` reflecting its snout shape, dorsal crest, belly curvature, peduncle thickness, and fin insertions. Two species of one biome may share a family, never the whole set. Look at the batch as a group: if three fish in the same band read the same colour or silhouette, differentiate them.
- **Clean Cel-Shading over Dithering (`PILOT_DITH = 0.0`)**: Do not use micro-dithering (2px checkers) on clean-water biomes; it creates gritty noise at 1:1 scale and ruins smooth cel-shaded volumes. Use solid banded color clusters (4-15px chunks).
- **Selective Outlining (Sel-out)**: Outline values must stay in the readable range (OKLab L 0.28-0.38) with a lit top dorsal contour catching ambient tank light. Never use pitch-black cutout lines (0.16) on light water.
- At most two or three motifs; nothing finer than 2 px except one defining line; repeats spaced at least their own width; no
  1 px checkers; spots via `scatter()`, not grids; lines along the body straight (`m_hline` / `m_stripe`).
- Signature colours on fins use `sig=True` (denser, rays to the edge) - plain clear fins barely show a band.
- Deep bodies (sunfish, carp) light up over most of their area: lower `tone0` and raise `tspan` to darken them while keeping the
  highlight. Small silver fish: raise the belly with `F.lightc = (0.32, 0.45, 0.9, 1.3)`.
- Light tones of a muted complement family can read salmon / mauve on green water (fs copper, ms mahogany): desaturate its tones
  4-5 or shift the family one step darker (`['#dark', F[0], F[1], F[2], F[3], F[4]]`) for that species.
- Bright accent bellies under belly shading turn mustard: give them a ramp lifted two steps (`ms2.gold_belly`).
- Kept drawings (`Recolor`): if the result is too loud or pale, pass the family shifted one step darker as the base.

### Review checklist (before sending a batch)
- Each fish separates from the water at its own depth (`sceneband`): dark coloured outline, chroma and hue, body median L 0.50-0.64.
- Value layout like its 3 nearest-shape refs (`v4/lib/refprofile.py`): light band upper-middle, belly not dark, back row not the brightest.
- No pale / washed bodies, no muddy patches, no pink where brown was meant, no near-black stripes, no ghost-pale fins.
- Fins lighter than the body with clean margins; head and tail a step darker than mid-body; large marks slightly irregular,
  small spots / rings / thin lines exact.
- Every `# set:` element is actually visible at 1:1 (`pxview`); if a planned element does not read (e.g. tiny head stripes),
  say so in the message instead of claiming it.
- `check.py` clean (kept drawings may legitimately fail A=C - say which and why).

## Stage 2 - reference match (v4): shading, texture, fins and fin motion
Clear spring went through it in October 2026 (about 15 review rounds; result in its README, "Style v4"). The tools are in
`.agents/tools/creature_gen/v4/` (every script has a docstring).

### Scope and prerequisites
- A biome is ready for v4 when its stage 1 is installed: colour families in `pal.py`, a gait table in `gait.py`, species
  modules with `# set:` comments. v1 biomes (bb, by, cw, uc in Oct 2026) get v3 first.
- The tune stages (`tune.py`) cover **swimmers**. The reference fit (`fit_light.py`) also covers **bottom fish** (a `Fish` with
  `crawl=True`, `--kind crawl`, compared with the refs' crawling fish; snails / shrimps / crabs are left out of the match).
  **Non-fish animals** (crayfish, crabs, snails, turtles, salamanders, newts) are drawn in `crawl2.py` (see "Non-fish animals"
  below); their params entry (`stage: parts2`) sets `PILOT_FIT=ref`, `PILOT_PARTV2=1` and `PILOT_PARTFLOOR=0.16`. Biomes not
  yet redrawn keep their part-built / kept drawings with `PILOT_PARTFLOOR` only.
- v4 never changes anatomy, sets, markings or families. It changes how bodies are lit and textured and how fins are drawn and
  move. Swimmer frame sizes stay fixed so file names, `.import` files and scenes stay valid; a bottom fish entering v4 can change
  height by a pixel or two through the fin model (cs cascudo 48x22 -> 48x20) - `install.py` rewrites its scene, and the old sheet
  has to be moved away by hand on the device (no delete permission).
- `ac`, `bw`, `pf` are the accepted references - never restyle them. They are three dialects (ac countershaded and muted, bw
  top-lit with a strong hue drift, pf saturated, opaque coloured fin margins); a target must be inside the family, not equal to
  one dialect.

### Khoi's art decisions (binding; they came out of the cs reviews)
1. **No highlight areas.** The refs do not paint a bright spot; light only describes the body's curvature, its pattern and its
   colour. A round / elliptical bright patch on the body is a defect ("vùng sáng chỉ nổi trên 1 vùng").
2. **But do not remove light by capping tones.** Capping every body at a middle tone made bodies flat (one colour over 38% of the
   body vs 14% in the refs). The refs keep their light tones; they climb in small even steps (~0.10 OKLab L, pf 0.085) and sit in the
   upper third of the body, with neighbouring tones mixed in small clusters.
3. **The brightest pixels must not jump out** of their surroundings (bw: the top tenth of the body is ~0.13 above its neighbours;
   our v3 palette jumped 0.23 from tone 3 to tone 4). Study bw when in doubt.
4. **Light near the dorsal fin, not mid-body** for deep-bodied fish (banded cichlid), and the back under the dorsal fin must not be
   darker than the body (pacu, redbreast).
5. **Glossy species can be made matte on request** (pacu, banded cichlid): no light tone above the body tone. A matte body still
   needs visible tone mixing, otherwise it reads as "too smooth" next to its neighbours of the same shape (banded cichlid vs
   chanchito; redbreast) - keep a small but visible step (0.06-0.09) between the mixed tones, not 0.03.
6. **Fins move with their own system per fin kind and per species** (gait), never one motion copied to all fins.
7. Compare like with like: a species against reference fish of the same shape / size; avoid the average trap (see Method).
8. Every review shows previews with **species codes** (CS01..CS30 in module order), the installed sheet, the previous round, the
   pilot and the diagnostic maps; Khoi answers by code.

### Method (why the numbers are trustworthy)
- **Never decide on medians.** A median can sit inside the reference range while every species is clamped to one value (the cs
  bottom outline was identical in all 30 species) or while half the species are off in opposite directions. Report for every
  metric: share of species inside the reference p10-p90 band, which side the misses fall on, the spread ratio (species too alike?)
  and the distance to reference fish of the same shape.
- **Do not trust a rule set you wrote yourself.** The first 17-metric checker said "pilot indistinguishable from a reference
  species" while a 110-feature battery showed flat bodies, missing outline at fin junctions, lone-pixel glints and striped fins.
  One of its rules ("enough 1-pixel marks") had even pushed the tuner to scatter lone pixels. Use the full battery
  (`v4/lib/battery.py`) plus visual checks, and when Khoi points at something, find the metric that captures it before fixing.
- **Calibrate separability.** Each reference dialect is itself ~100% separable from the other two by a classifier, so "the pilot
  is separable" is no failure. Use the kNN distance in feature space next to the dialects' own distances (ac 0.85, bw 0.89,
  pf 1.06 median; cs went 1.10 -> 0.87).
- **Stratify** where colour behaves differently: near-neutral (silver / grey, chroma < 0.04) vs coloured species; bright water
  (L >= 0.6: bodies below the water) vs dark water (bodies a little above it).
- **Rules that hold in all three dialects** are targets (fins: no ray alpha, smooth base-to-edge alpha, 10+ fin colours, fin tone
  close to the body, tail moving as one piece). Dialect-specific traits (pf opaque coloured margins, ac very pale fins) are
  choices, not targets.
- **Look at the pixels.** Every round: the review pages at 4x, the nearest-shape reference sheets, the diagnostic maps, the full
  sheets and the motion GIFs. Metrics find candidates; the image decides.

### Commands (run from `.agents/tools/creature_gen`; outputs go to `<repo>/_gen`, gitignored)
| Step | Command | Notes |
|---|---|---|
| baseline | `python3 v4/verify.py <pre> <dir-with-current-sheets>` | e.g. `assets/creatures/<cat>/<biome>`; refs are cached in `_gen/v4_cache` |
| body stage | `python3 v4/tune.py <pre> body [names] [-j 2]` | `_gen/v4_<pre>/body/`; ~3-7 min per species per core |
| fin stage | `python3 v4/tune.py <pre> fins [names]` | `_gen/v4_<pre>/fins/`; starts from the body result, body knobs frozen |
| review | `python3 v4/review.py <pre> _gen/v4_<pre>/fins --prev <previous round dir> --refs 6` | pages, sheets, GIFs, nearest-shape refs, codes.txt |
| verify | `python3 v4/verify.py <pre> _gen/v4_<pre>/fins --prev <dir>` | report.txt: battery, light, profile, fins, motion |
| fix one species | `OV_<name>="tmx=3;dith=1.3;kt=0.7" python3 v4/tune.py <pre> body <name>` | seeds / fixes knobs before the search (see below) |
| reference fit | `python3 v4/fit_light.py <pre> [names] [-j 2] [--tag ref] [--kind crawl]` | the final light pass (Steps 6): each fish fitted to its 3 nearest-shape refs - profile at their own contrast, volume, belly floor, fin lightness - with clean fins and organic marks; writes `_gen/v4_<pre>/<tag>/` and `params/<pre>_<tag>.json`; ~2.5 min per species per core; merge into `params/<pre>.json` after Khoi's ok |
| freeze | `python3 v4/export_params.py <pre>` | writes `v4/params/<pre>.json` (exact PILOT_* env per species) |
| build | `DIVIN_GEN_OUT=<fresh dir> python3 v4/build_v4.py <pre> [names]` | builds every species listed in `params/<pre>.json` - swimmers, bottom fish and part-built crawlers (`_swim_` / `_crawl_` from the species) - sheet + .aseprite in `paths.out_dir(pre)`; must equal the approved pilots pixel for pixel. `build.py` (STYLE=v3) first only for species not in the params file |
| install | `DIVIN_GEN_OUT=<same dir> STYLE=v3 PRE=<pre> python3 install.py <module> [names]` | per module; scenes get the gait fps. Without the build.py step pass the swimmer names (install stops at a species missing from the build folder) |

`python3 cs_v4.py` is the cs shortcut for `v4/build_v4.py cs`.

### Steps
0. **Baseline + study.** `verify.py` on the installed sheets. Read the report as distributions (Method). Make the review package
   of the installed sheets with `--refs` to see each species next to its same-shape references. Write down, in Khoi's terms,
   what is off (flat / glossy / outline / fins / motion) with the numbers.
1. **Body stage** for every swimmer (`tune.py <pre> body`). It tries tone cap 4 and 5, then searches the knobs below against
   `lib/rulecheck4.py` (v2 checks + battery bands + bw light rules). Two cores: ~1.5-2 h for 30 species. Run it in the
   background and keep the session alive (a background process outlives one tool call only in the cloud container, not on the
   device shell).
2. **Fin stage** (`tune.py <pre> fins`) against `lib/fincheck3.py` (rules true in all dialects + motion signature), body knobs
   frozen, body checks kept as a light guard.
3. **Review round** (`review.py` + `verify.py`). Send Khoi: the review pages (installed | previous | pilot | diagnostics), the fin
   pages, the motion GIFs, a short table (reference IQR vs installed vs pilot, share of species inside) and what is still off.
   Ask him to answer by code. Wait for his answer.
4. **Fix by code.** Re-tune or re-render only the named species with `OV_<name>` overrides; check the fix against its
   same-shape neighbours in the biome (CS12 vs CS13) and the references; show the before / after; repeat 3-4.
5. **Install after "ok"**: `export_params.py`, `build.py` + `build_v4.py` into a fresh `DIVIN_GEN_OUT`, compare with the approved pilot sheets
   (pixel-identical, all species), `install.py` per module, check `git status` (only the biome's sheets / .aseprite / README; scenes
   unchanged when frame sizes are unchanged), README "Style v4" + "Shading and fins (v4, swimmers)" sections (template: cs),
   hand over the commit message (no trailers, never push).

6. **Reference fit** (cs, 31 Oct 2026 - the pass that made cs read like ac / bw / pf). `fit_light.py <pre> -j 2 --tag <tag>`, then
   `--kind crawl` for the bottom fish. Review now | new for every species on the biome's water (4x) and in the game. Check bellies
   (`refprofile.profile` rows 7-9 >= 0; a species whose own dark marks sit in those rows may stay a little below, cs ironcolor
   shiner / spotted pyrrhulina) and keep a species' earlier light when the fit turns it muddy (cs golden dorado: earlier knobs +
   `FINCLEAN` / `MARKJIT` / `ENDK 0.15` by hand, noted in its `fit.note`). Merge the entries into `params/<pre>.json`, add
   `{"module": "<mod>", "stage": "parts", "env": {"PILOT_PARTFLOOR": "0.16"}}` for each part-built crawler, build all species
   into a fresh folder, compare with the review renders, install per module. A species missing from `params/<pre>.json` starts
   from the tune defaults (`tune.START` / `FSTART`): the cs bottom fish and the whole of fs (31 Oct 2026, 34 fish, no tune
   stages) went that way, so a biome can go straight from stage 1 to this pass. Order that worked: a 6-species pilot (varied
   shapes, the worst offenders), then the rest, then the bottom fish (`--kind crawl`), with the part-built crawlers rendered with
   `PILOT_PARTFLOOR=0.16` alongside.

### Knobs (per species; `v4/tune.py`, read by `swim.py` / `v4/render.py` as `PILOT_<KEY>_<name>`)
| Knob | Env | What it does | Typical |
|---|---|---|---|
| tmx | TMAX | highest body tone (3 = matte, 4, 5) | 4-5; 3 or 4 + small ts for matte |
| ts | TOPSTEP | lightness step of tones 4 / 5 above tone 3 | 0.11 (0.06-0.09 matte-ish; never < 0.06) |
| t0, spk | TONE0, TSPANK | tone offset / span of the light ramp | -0.9..0.6, 0.7..1.6 |
| lc, kt, kb | LIGHTC | light centre (0 = back) and fall-off up / down | lc 0.26-0.40; kt 0.35-0.8 (higher = darker back) |
| dith | DITH | neighbouring-tone mixing in 2 px clusters, lone pixels removed | 0.7-1.8 |
| tk | TAILK | tail darkening | 0.3-0.55 |
| c0 c1 c4 c5, dkc | CS, DKC | chroma per tone, dark-tone desaturation | |
| rl, rd | ROT | hue drift of lights toward yellow / darks away | 10 / 8 |
| olc, flr | OLC, FLOORREL | outline chroma; bottom outline floor relative to the body | 1.0, 0.42 |
| findl, fcd | FINDL, FINDL_CAUD | fin membrane tone vs body (fins stage), tail offset | -0.05..0.05, +0.06 |
| fgr, fms, fml | FINGRAD, FINMOT, FINMOTL | membrane bands base->edge, soft mottle share / strength | 0.12, 0.35, 0.06 |
| raydl, rmx | RAYDL, RAYMIX | ray colour line (no ray alpha) | 0.04, 0.6 |
| famid | FAMID | fin alpha level (base ~180, edge ~155) | 160-185 |
| ampv, ampd, fbw | AMPV, AMPD, FINBASEW | ventral / dorsal sway, tail swings as one piece | 1.0-1.3, 0.8-1.1, 0.5 |

Fixed switches (all off by default in `swim.py`, so other biomes and `build.py` are untouched): `FIN` / `FIN2` fin models, `FINJ`
outline at fin junctions, `FINLOOP` dorsal / anal loop motion, `STEER` outline hue out of the discord band, pupil / catchlight
tinted by the water (`v4env.eye_colours`). Reference-fit switches: `FIT=ref` (no water-band gap / hue steer), `DARKMAP` (+ `DARKL`),
`REGDL_<name>` (back / flank / belly value offsets), `ENDK_<name>` (end darkening), `MARKJIT_<name>` (mark wobble),
`FINCLEAN_<name>` (fin spikes removed), `OLFLOOR_<name>` (outline floor, set by `fit_light.py` from ms on) in `swim.py` /
`v4/render.py` / `v4/build_v4.py`; `PARTFLOOR` in `parts.py` and `recol.py`.

### Acceptance (targets from ac / bw / pf; `v4/lib/rulecheck4.py`, `v4/lib/fincheck3.py`)
- Body: largest one-colour area <= 26% of the body; top-3 colours <= 59%; brightest 5% at L 0.72-0.91 (matte species excepted);
  no lone pixels (<= 1.4% of the interior); light step around the brightest tenth 0.06-0.18 (bw deep 0.13); light centre 0.26-0.42
  from the back (bw 0.33); back band -0.02..+0.16 vs the body median; profile top->bottom close to the refs
  (-0.06, +0.10, +0.13, +0.05, +0.02, -0.20).
- Outline: outline where the body meets a translucent fin (refs -0.27); bottom outline 0.17-0.40 and varying with the body; pupil
  0.145-0.172; eye contrast <= 0.81.
- Fins: tail alpha stripes (across / along) <= 0.70, alpha falling with distance (<= -0.6), 8+ colours per fin, dorsal / ventral
  tone within -0.06..+0.18 of the body, no linear ray stripes in lightness (<= 1.15).
- Motion: tail swings up-down as one piece (>= 60% of tail pixels change per frame; refs 83-93%); dorsal / ventral move at the
  tips (base change <= 0.36 / 0.45), sway 0.18-0.42 / 0.25-0.66 px, and do not mirror the tail (refs: only 23-47% swing
  symmetric). Ripple fins can show ~0 centroid sway while their margin moves - check the GIF. Frames A = C; no pixel on the
  frame border that the installed sheet does not have.
- Whole sprite: kNN distance to the references not farther than a dialect is from the others (p90 <= ~1.3); features outside the
  reference p10-p90 per species not above the refs' own count (median 15).
- Known open gaps after cs (candidates for the next biome): fewer colours used only once (0.29 vs 0.35-0.61), fin alpha levels
  (15 vs 19-42), the anal fin follows the tail's vertical direction in 54% of species (refs 80-92%).

## Pitfalls met
### Stage 1
- **Silhouette homogenization ('na ná nhau')**: Reusing generic body archetypes (`MINNOW`, `TETRA`, `DEEP`) across 20+ species made the biome feel repetitive. Every species must have a custom biological profile (`P`) defining snout slope, dorsal crest, belly curvature, peduncle thickness, and fin insertions.
- **The 'bracket the water' fallacy**: Forcing bodies darker than water ($L < 0.52$) and banning warm yellow/amber hues (45-110°) turned fish into dull grey-teal blobs. Restoring natural body lightness ($0.55-0.80$) with warm golden catchlights (`#fff4d4`) and deep aqua shadows (`#103436`) gave vibrant separation without dirtying the fish.
- An edit that appends `# comment` inside a replaced line can swallow the rest of the line - check the result.
- Changing a shared helper (`fs3._crayfish`, `fs3.cat_fins`, `sp4._turtle`, `recol.Recolor`) affects other biomes; keep hex
  callers on their old path and rebuild the biomes that import it to confirm nothing else changed.
- The FS family change for batch 2 (R1 light tones) altered four approved batch-1 species slightly - report such knock-on effects.

### Stage 2
- **Micro-dithering noise**: `PILOT_DITH > 0.4` produced noisy salt-and-pepper grain at native 1:1 scale that destroyed cel-shaded volume and made sprites read as dirty/gritty ('thô, gai góc'). Clean banded clusters (`PILOT_DITH = 0.0`) restored crisp reference-grade clarity.
- **Cut-out sticker outlines**: `OLFLOOR = 0.16` (near-black) created harsh sticker borders against bright limestone water. Selective outlining (sel-out `0.28-0.38`) with lit top contours solved this.
- The v3 colour theory (bracket the water, banned hue band, half chroma) was never measured on the references; it made cs / fs
  bodies 0.2 darker than their water and muddy. Measure the references first, then design (see "Colour and value").
- Averaging the 3 nearest refs' profiles flattens them (spread 0.130 -> 0.105): the first reference fit gave bodies ~25% too flat
  and no darker ends. Fit the mean shape at the refs' own contrast, plus the whole-body spread and the end darkening.
- More contrast brought dark bellies back (12 cs species in the first try) -> the fit keeps a belly floor.
- Front fins lie over the body: lightening them (`FINDL`) moved striped mullet's body profile by 0.12 -> every fin candidate is
  scored with the whole cost on its own render.
- Wobbling every mark turned 1-3 px spots into glyphs, scute rows into blobs and 1-px lines / rings into broken dots -> only thick
  marks of 16+ px wobble.
- Rebuilding a v4 biome with `build.py` alone puts the v3 look back: `install.py` copies whatever is in the build folder -> always
  run `build_v4.py` after `build.py` for that biome.
- Capping tones to kill a highlight flattens the body -> use small even steps + tone mixing; cap only for an explicit matte request.
- A matte cap at tone 3 leaves no room to mix tones in the upper body -> use tmx 4 with ts 0.06-0.09 and dith 1.5-1.8 (CS12, CS16).
- Too-small light step (0.06) reads smooth at 1:1 -> 0.09 (CS16).
- High kt darkens the band under the dorsal fin (pacu kt 1.2 -> 0.7).
- Whole-fin sway applied to dorsal / anal makes all fins move alike -> only the tail sways whole; dorsal / anal keep the gait.
- Single-pixel "texture glints" are not how the refs texture bodies -> lone pixels are a defect; texture = mixed neighbouring tones.
- Small / tiny reference sprites can fail measurement (ac small_golomyanka) -> scripts skip them.
- A metric that is the "brightest 10%" of the body always marks 10% (or more when colours tie): read the diagnostic maps for shape,
  not area.
- `e_pupil_L` / `eyedom` measure the darkest pixel in the head zone: species with a black eye stripe or mask (blacknose dace,
  pike cichlid) can fail them by design - check the eye in the 4x page instead of chasing the number.
- Signature patterns (lateral silver / pale stripes, red tails with bars) legitimately fail light-step or fin-texture rules; say so in
  the review instead of tuning them away (cs: silverside, ironcolor shiner, piraputanga).

### Tools and environment
- Device shell (Claude desktop bridge): 180 s per call, background processes die when the call ends, files cannot be deleted
  without a permission grant (build / tar fail on overwrite-by-delete) -> run tuning in the cloud container, build on the device
  into a fresh `DIVIN_GEN_OUT`, copy with `cp -f` from a temp folder, never rely on `rm`.
- Re-sending a file to the device under a staged name used before can deliver the old content -> stage every new version under a
  new name and re-check the content on the device (`grep` a value) before building.
- Preview images were cached by file name: write every iteration to a new name.
- Deleting old-size sheets in the project folder can need a permission grant; `install.py` stops half way without it.
- `git` in the project folder: a stale `.git/index.lock` blocks commits; remove it only when no git process runs.
- `pgrep -f <pattern>` in a wait loop matches the loop's own shell command and never ends -> wait on a PID or an output file.
- The workspace shell cannot download images (the proxy refuses image hosts) -> look at species photos in the built-in browser.
- A "cute" profile without photos made the axolotl about 1/3.6 deep (real ~1/7) and a fin the colour of the body read as more
  body -> check proportions against photos; fins translucent and a little lighter than the body.
- Constructing a species object outside `render.py` needs `swim.use_v3(pre)` first (the species code reads the v3 colour families;
  without it `ramp('R1')` fails) - `fit_light.py` does this before sorting fish from part-built crawlers.
