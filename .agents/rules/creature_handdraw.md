---
description: Hand-drawing creature sheets in the pf / bw / ac style with the code in .agents/tools/handdraw. Remake v3 (25 Nov 2026, current) - volume-first rendering (volume.py), shape / fins / barbels from photos, moderate sizes; it supersedes the v2 look on every biome. Remake v2 (Nov 2026): every species decided on its own from photos and from the bw / pf / ac fish studied pixel by pixel - shape, palette, pattern, shading, fins - previewed old | new | ref on its biome water, installed after Khoi's ok. Also the v1 process still behind the installed cs / fs / ms sheets, non-fish animals, install and commit, and Khoi's review lessons.
trigger: "When redrawing or adding creatures by hand in the reference style (pf / bw / ac look); when making creatures for a new biome; when continuing the remake of marsh swamp / clear spring / forest stream; when Khoi says creatures look unlike pf / bw / ac (shape, colour, shading, fins, texture)."
---

# Hand-drawn creatures (pf / bw / ac style)

The pf / bw / ac creatures are the accepted references and are never restyled. Every other biome is drawn in code, pixel by
pixel, from photos of the real animal, to look like it belongs next to them. Sheet layout and base rules: `pixel_art_guidelines.md`;
the old generator process: `creature_workflow.md`.

Status (25 Nov 2026)
- **Remake v3** (current, section below): Khoi judged that only pf, bw and ac meet the standard - the v2 remakes of cs / ms still
  read as another game.  Clear spring done in v3 and installed 25 Nov 2026: all 40 species, 7 batches approved (`remake_v3_cs1.py` .. `cs8.py`).  Forest stream done in v3 and installed 25 Nov 2026: all 42 species (`remake_v3_fs1.py` .. `fs7.py`; the two salamanders hand-placed in Aseprite, see the fs README; they were redone 25 Nov with deeper bodies and near-upright legs, `sal_fix_fs.py`).  Marsh swamp done in v3 and installed 26 Nov 2026: all 42 species (`remake_v3_ms1.py` .. `ms5.py`, `amphib_ms.py`, `remake_v3_ms7.py`).  Billabong done in v3 and installed 26 Nov 2026: all 41 species (`remake_v3_bb1.py` .. `bb7.py`; the Arafura file snake replaced by the sleepy cod, no snakes in the game).  Bayou done in v3 and installed 26 Nov 2026: all 41 species (`remake_v3_by1.py` .. `by7.py`; the rainbow snake replaced by the mississippi map turtle; crabs keep the shared front-on layout, Khoi's choice).  Underwater cave done in v3 and installed 26 Nov 2026: all 40 species (`remake_v3_uc1.py` .. `uc6.py`; pearlfish, blue devilfish and common octopus keep their old silhouette and colours re-shaded with `restyle.py`; the slipper lobster hand-placed; no mouths on any creature).  Cold water done in v3 and installed 26 Nov 2026: all 40 species (`remake_v3_cw1.py` .. `cw7.py`; atlantic cod 72x30 the showpiece without the old pale lateral streak; the halibut lies flat seen slightly from above; whelk and squat lobster hand-placed).  Cold seep done in v3 and installed 26 Nov 2026: all 41 species, a new biome (`remake_v3_sp1.py` .. `sp7.py`; 41 scenes created and registered in `sp_aquarium.tscn`; six jaw fish keep their teeth; long thin deep-sea serpents on `serpent.py`; the deep-sea octopus on the uc octopus pose; jellyfish, squids, dumbo octopus, swimming sea cucumber and the sessile species are in the README reserve list until their classes exist).  Every v3 fish goes through `paired.py` (fins that show).  Study, value maps
  and measurements: `Claude outputs/pipeline_study/` (gitignored); plan for the 26 empty biomes: Claude Doc
  "Divin - Cach pf/bw/ac duoc lam va pipeline cho 26 biome con lai".
- **Remake v2** (sections below, superseded by v3 for the look; its tools and review lessons still apply): batch 1 installed `4a3ab03f` - ms crucian carp, golden shiner, tench, european perch,
  pumpkinseed; fs creek chub; cs pacu. Next: the other ms fish, then ms crawlers / bottom fish, then cs, then fs.
- **v1** (still installed for every other cs / fs / ms species): the earlier hand-drawn pass (sections "v1" below). Its look was
  rejected in review (rounder / bigger bodies, many-colour gradients, noise texture, plain fins) - redo each species with v2.

## Remake v3 (25 Nov 2026, current)
Why v2 still missed (measured per species against the pf / bw / ac p10-p90 band, then confirmed by eye on value maps):
- **Volume.**  pf / bw / ac bodies are one lit mass: the base tone covers the upper half, the lower ~45 % darkens one step per row to
  the belly, the tail end is a step darker, and colour regions differ in VALUE (the pf ram's orange belly is darker than its lavender
  flank).  v2 bodies sat at one value (L range p95-p5 0.34-0.38 vs refs 0.50; >= 0.45 in 4-9 of 30 cs / ms fish vs 15-22 of 30 refs),
  with a darker back row (12 of 17 cs fish vs 0 of 15 pf) and regions that changed only hue (the redbreast's orange belly was as
  light as its flank), plus heavy outlines: they read as flat cut-outs.
- **Too few tones** (13-14 per body vs 24-67, 8 tones covering 96-98 % vs 60-88 %) and chessboard scale textures.
- Not the background: pf / bw / ac fish still look right on the cs / ms / fs backgrounds, cs / ms fish stay flat on pf / bw / ac.
  But the cs and fs backgrounds were overlaid with smooth gradients to rescue the fish (cs far layer 51 -> 1240 colours, fs 142 ->
  1708; pf / bw / ac / ms keep 15-264): re-check them once the fish are redone.

Khoi's rules (25 Nov 2026):
- Shape, pattern, fins and barbels follow photos of the species; build a new module when one is missing.  Do NOT take a shape from
  a reference species.  Exceptions: size stays moderate (only small changes, so a full tank is not cramped) and colours fit the
  biome background (as bw does).  pf / bw / ac are references for HOW to render only (volume, colour steps, outline, fins).
- **No highlight streak.**  The base tone is the lightest broad region (pf ram / bw eartheater / severum: the lightest tone covers
  29-49 % of the body, 2-8 rows deep, and is not lighter than the upper half).  The first pilot added a thin lit band (+0.07, 1.8
  rows, nudged warmer) and Khoi rejected it as glossy.  Very light pixels come only from markings (tiger barb gold bands, omul stripe).
- Fins and barbels get the same care as the body: each fin from the photos (spines, soft rays, rims, colour, alpha), barbels as 1 px
  pale lines (alpha ~190-206, like the ac Biwa catfish) that sway a pixel with the gait.

How (`volume.py`, species in `remake_v3_*.py`):
- `Vol(cr, top=(-1,), belly=(-4, -3, -2, -2, -1, -1), frac=0.45, step=7.0, tail_steps=-1)`: materials as CIE LCh at their base
  value; rows from the top edge take `top`, rows up from the belly edge take `belly` (darkest first) over `frac` of the smoothed
  column height, so bands follow the contour without vertical seams; the first belly step is mixed in 2 px clusters.  Shadows keep
  their chroma (x0.96 per step) and lean redder on warm hues, toward teal on cool ones; no warm / chroma boost on light tones.
- Marks: `mark(pts, dk=steps)` moves along the value steps (spots that keep the volume), `mat=` changes the material, `fixed=` is
  a flat signature colour (ear flap, ocellus, cheek streaks).  `barbel(cr, root, ctrl_pts, col, alpha, sway)`.
- Countershaded species (silver or white-bellied: pintado, ac whitefish) keep a pale belly MATERIAL and a short `belly`.
- Check: `checks.py <biome> <module>` and `stylecheck.py <sheets>` against `creature_style_standard.md`, then the review board
  (`Claude outputs/pipeline_study/batches/batch_board.py`: old | new | ref, value map, frames, GIF).
  Pilot numbers: L range 0.36-0.50, 38-50 body colours, outline -0.15 L, lightest tone 46 % of the redbreast body.

## Khoi's rules from the coral reef (27 Nov 2026)
- **One mass.**  Where the fins carry the body's colour or pattern (tangs, angelfish, butterflyfish, triggerfish, most reef fish),
  body and fins are ONE mass: no seam outline between them, as in the photos.  Build the whole traced silhouette at rest with
  `solidfin.Solid(T)` (`.D` body, `.fins`, `.full`); only the outer silhouette is outlined.  A fin with its own colour (a pale clear
  pectoral, a red-rimmed fan) may keep its edge.
- **Fins only.**  The animation moves the fins - and legs, claws, antennae, gills, rhinophores, arm tips, lures - never the body:
  the body pixels are identical in every frame.  `solidfin.flutter(im, f, amp, rear, wave)` runs a travelling wave along the fin
  edges; `pectoral.flap_pectoral(...)` rows a labriform pectoral in `cr.extra`.  Floor animals keep the body's floor line fixed
  from the rest pose (never `_floor()` on a frame whose lowest pixel is a moving limb).
- Levelled: a traced fish whose axis tilts in the photo is levelled first (`trace.level_axis`).
- Eyes: `remake_v3_ce4.clear_eye(im, x, y, ring, big=False)` - pupil, catchlight and three ring pixels behind / below; check that
  bands, spots or limbs drawn later do not cover it.  A species whose eyes are hidden in life (nudibranchs) has none.
- Floor animals: the clown frogfish walks on ONE pair of paddle-like pectoral fins (near one over the flank, far one behind), its
  belly on the floor; crustaceans and molluscs are made recognisable by their signature parts (mantis shrimp: raised head, stalked
  banded eyes, folded club; harlequin shrimp: petal claws; boxer crab: anemone pom-poms; cuttlefish: big head, broad pink arms).

## Khoi's rules for v2 (7 Nov 2026)
- Custom everything per species - shape, colours, pattern, shading, fins. No template applied to all; helpers are only tools.
- Shape is part of the style: follow the art rules of the references (proportions, contour), or bodies look foreign.
- Fins: decide each fin of each species from many reference fish, not one; if no module draws what a species needs, write one.
- Patterns / textures varied and true to the animal (scales, bars, spots, sparkle, marbling, stripes, vermiculation...).
- Colour and texture follow art rules: value structure, hue harmony, saturation against the water and the body, a focal point.
- Study bw first, then pf / ac, species by species; never decide from a median or an average. Ask Khoi when still unsure.
- Analyse and verify before changing things in bulk; check every species visually before and after a method change.

## What the references actually do (read pixel by pixel with `refgrid.py`, Nov 2026)
Not averages - each point names the fish it was read on; pick per species.
- **Palette discipline.** One ramp of ~6 tones per material: eartheater 79 66 54 41 24 8 L, festivum 71 60 48 33 20 7: three even
  ~12.5 L steps, then two bigger ones to near black; hue held (yellows drift a little warm), chroma held down to about L 40.
  Patterns reuse ramp tones (arowana scale separators = the first shadow tone, pike cichlid spots = the two darkest) or a small
  ramp of their own (leporinus yellow bars 84 74 62 50 37). Bodies use 16-52 colours, 8 colours cover 80-96 %. No random noise
  on bodies (isolated-pixel share 0.00 on 6 of 9 bw fish); "texture" is a designed pattern.
- **Outline.** The lit top / head edge is one warm dark (bw: #543221 on eartheater, festivum, diamond tetra, pike cichlid,
  discus); the belly edge is the darkest tone of the body ramp.
- **Back.** One rim row under the top outline, 10-15 L darker (eartheater -13, diamond -15, discus -10, festivum none). A darker
  dorsal band only where the species has one (arowana 2-3 rows).
- **Belly / volume.** Rows above the bottom outline, one tone per row, thick under the deepest belly and thin to 1-2 rows at head
  and tail. Every species differs: eartheater 4-5 rows down to L 24; festivum 5-7 rows crossed by 1 px vertical lines; discus
  darkens top AND bottom like a disc; pike cichlid darker toward the tail; arowana / diamond tetra let the scale / sparkle pattern
  run into the shadow one tone down, so the shadow edge is broken by the pattern. Keep it moderate, never forced.
- **Saturation and lightness against the water.** bw natural fish sit about at the water's chroma and +35..45 L lighter
  (eartheater C34 on water C34); pf ornamentals up to 2x the water chroma; ac fish muted. Dark species stay dark (leporinus,
  knifefish). Our water bands (30-60 % height of the installed backgrounds): ms L33 C26 h129, cs L49 C21 h-176, fs L53 C37 h146.
- **Shape.** Bodies follow the species' real proportions: length / depth arowana 3.9, taimen 4.8, eartheater 2.2, discus 0.96.
  A normal fish is 8-15 px deep (only disc fish deeper: festivum 21, discus 28), body length 0.65-0.88 of the canvas, deepest
  point 0.33-0.55 from the tail, a real peduncle (0.2-0.5 of the depth), a narrowing snout, the back usually arching more than
  the belly, a clean staircase contour (runs growing and shrinking evenly, no 1 px bumps).
- **Fins - variety across the 25 refs.** Dorsal: long and low (pike cichlid, eartheater), tall and narrow (diamond tetra, congo),
  spiny with points and a black spine (ram), two-part in two colours (boesemani), wrapped round a disc (discus), pushed back to the
  tail (arowana, burbot). Pelvics: narrow 2-3 px blades (diamond, congo) or 1 px filaments (eartheater, festivum, gourami).
  Tails: fan (eartheater, ram), slim forked lobes (leporinus, omul), long white centre ray (congo), heterocercal (sturgeon).
  Edges: coloured rims (eartheater, ram, boesemani), white rim (congo), pale leading edge (char), soft darker rim (festivum),
  none (small ac fins). Inside: one membrane colour (+ a lighter tip tone), rays as 1 px lines (regular: congo; broken: festivum,
  eartheater; none: small ac fins), spots (eartheater, ram), a dark base block (leporinus), body stripes running on (danio).
  Alpha 155-225 in a few steps, denser at the base and the rear. Tails ~0.5-0.65 of the body depth long, 0.8-1.1 deep.
- **Fins must read against the water.** Dull fins are +20..+45 L over the water (omul +31, lenok +27, eartheater +29, arowana +36);
  vivid fins may sit near the water's L but dense (discus +8 / alpha 216, gourami +6 / 223); only sturgeon has dark fins at the
  water's L, dense (196). Fin colour follows each species.

## Remake v2 steps (per batch of 5-7 species)
1. **Photos.** Wikimedia Commons search per species (built-in browser, `generator=search`, `filetype:bitmap`), shown as one
   grid; read body proportions, colour, value, pattern, head type, every fin (shape, position, colour, edge, rays, spots).
2. **References.** For each species pick the bw / pf / ac fish that solve its problems (body type, pattern, fins) and read them
   with `refgrid.py` / `shapecheck.py` - several refs per species is normal (one for the body, another for the fins).
3. **Design card** (comment at the top of the species function): photo reading, refs used, ramps (L / C / h against the water),
   pattern, shading layout, each fin (shape, colour, rays, edge, alpha, extras), proportions.
4. **Draw** with the v2 tools: `shapes.body()` -> `pal.Paint` (regions, marks, top rim, belly) -> `pal.outlines` -> fins from
   `finpoly` with a per-fin `fx` dict -> extras (barbels, fin spots after render). Missing capability = new helper first.
5. **Check** `build.py` (+ `PFD_SNOUT=0`, the default), `checks.py` 0 problems, `shapecheck.py` against the refs, frames stable.
6. **Preview** with `remake_board.py`: old | new | the ref used, each on its biome water, 5-6x; send it with the design cards in
   short form; wait for "ok"; fix only what Khoi names and resend that.
7. **Install**: PNGs over the old ones (same names / sizes), `.aseprite` rebuilt (one frame per cell, 0.12 s, tag `move`, verify 0
   mismatches), commit the sheets + modules + docs (conventional message, no Co-Authored-By / Claude-Session lines, VM identity
   `git -c user.name=KoinGame -c user.email=obezet12@gmail.com`), remind: Project -> Reload Current Project -> Don't Save.

## Tools (`.agents/tools/handdraw/`)
| File | What it does |
|---|---|
| `shapes.py` | v2 bodies: `body(cr, W, H, L, depth, m, ped, snout, top_k, a_tail, a_head, bot_tail, bot_head, head_drop, yc, arch, arch_waves)` builds a clean staircase profile from real proportions (`arch` = a resting curve for eels; 1-column bumps removed); `at(cr, u)`, `ypos(cr, x, v)`, `span()` place everything by fractions of the body |
| `pal.py` | v2 paint: `ramp(L, C, h, hue_drift)` (6 tones like eartheater), `Paint` index map (`region`, `mark` = pattern offset or another ramp, `top_rim`, `belly(seq, frac, tail_bias, below=stripe)`), `apply`, `outlines` (warm dark top / head, darkest tone below), `fins_v2` (per-fin `fx`: `col`, `tip`, `rays` lines/sparse/none, `every`, `ray_dl`, `rim` dark/light/colour, `lead`, filament `fil_col`, `spots` (colour, dx, dy, from) / `bands` (colour, step) on fins, `alpha`) |
| `finpoly.py` | v2 fin silhouettes as polygons: `edge` (dorsal / anal / pelvic: rounded, falcate, triangle, sail, low, square; `lean`, `flut`), `spiny` (spine points), `blade` (narrow pelvic / pectoral), `tail` (forked, emarginate, truncate, rounded, lyre, pointed; `fork`, `bend`), `filament` |
| `remake_b1.py` .. `remake_b9.py` | remake v2 batches (one design card per species): b1 crucian, golden shiner, tench, perch, pumpkinseed, creek chub, pacu; b2 amur sleeper, asian swamp eel, banded killifish, black bullhead, blackbanded / bluespotted sunfish; b3 european bitterling, european eel, grass pickerel, mandarin fish, medaka, ninespine stickleback. `remake_b2.blotches()` = irregular mottling; free spines = a fin dict per spine (b3 ninespine); b4 northern pike, northern redbelly dace, northern snakehead, okefenokee pygmy sunfish, paradise fish, rosy bitterling; b5 rudd, ruffe, sunbleak, three-spined stickleback, topmouth gudgeon, wels catfish. b6 bottom fish (move sheets: belly must reach the last row, `checks.py` floor test; yc = H-1 - depth*(1-top_k)). `remake_b4.rear_fin()` = anabantoid dorsal / anal rising to a pointed rear tip |
| `benthic.py` | bottom dwellers, from a pixel study of the bw / pf / ac move sheets: `flat_body()` (belly flat on the floor row for most columns, chin and peduncle lift, back arch + nape `hump`), `floor_pectoral()`, `crab_leg()` (front-on: out, knee, straight down; 1 px; gait phase), `antenna()`, `shell_disc()` + `shade_ball()` (lit top-left, dark bottom-right), `snail_foot()` |
| `crit.py` | non-fish parts: `seg()` / `chain()` / `poly()` pixel sets (w <= 1 = clean 1 px line), `paint()` / `over()` shade a set into `cr.extra` (lit top, mid, dark underside; no outline), `to_body()` adds parts >= 3 px thick (claw palm, head) to the body so the outline rings them, `dots()` |
| `remake_b7.py` .. `remake_b9.py` | b7 axolotl (`ribbon_fin()` = one fin fold over the back, round the tail tip and under it; gill crown = 3 rami stem + fringed feather), newts; b8 clown featherback (replaces the frog); b9 crabs (move / idle / wave), noble crayfish, pila conica, pond and softshell turtles |
| `frames_board.py` | all 4 frames of row 0 per sheet on its biome water, for animation checks |
| `handpix.py` | hand-placed pixel sprites: each part is a character grid (1 char = 1 px) + a palette, pasted back to front; frames swap only the moving parts. Use it when procedural geometry does not read at small size |
| `turtle_px.py` | chinese softshell turtle drawn with handpix (shell / head / tail grids, 3 front + 3 hind limb poses of ONE limb shape) |
| `remake_cs1.py` | clear spring b1: banded knifefish, buenos aires tetra, chanchito, coastal shiner, common snook, curimbata; `soft_ol()` = one outline colour for the whole body |
| `remake_cs2.py` | clear spring b2: ironcolor shiner, moenkhausia bonita, yellowtail lambari, spotted pyrrhulina, seminole killifish, tidewater silverside; `peduncle_wedge()`, `tail_streak()` (dark streak into the tail), `long_upper_lobe()` |
| `remake_cs3.py` | clear spring b3: swamp darter, florida flagfish, sailfin molly, pearl cichlid, pike cichlid, lake chubsucker; `dashed()` rows, `blob()` squares. Deep fish need a_tail / a_head >= 1.6 (lower values give pointed, shallow-looking bodies) |
| `remake_cs4.py` | clear spring b4: redbreast sunfish, spotted sunfish, suwannee bass, three spot piau, striped mullet, piraputanga; `ear_flap()` (sunfish opercular tab, optional pale rim) |
| `remake_cs5.py` | clear spring b5: piracanjuba, golden dorado, florida gar (beak = prof extended 10 px, 3 -> 2 px tall), pintado, gulf sturgeon (barbel pair copied from the earlier sheet); `spots()` |
| `crab_front.py` | true crabs front-on, generalised from `sp_d.pantanal_crab`: shaded oval carapace + texture + grooves, eye stalks, 4 mirrored legs (2 px upper segment up-out to a knee, then down to the floor, alternating light / dark pairs), 5x3 claw palms ringed dark (optional mitten hair), rows move / idle / wave |
| `shapes.narrow_mouth()` | caps the snout columns: tip <= 3 px, +2 px per column back |
| `volume.py` | v3 rendering: `Vol` (row-based volume, materials, marks, fixed colours), `C` (CIE LCh -> rgb), `dots`, `barbel`, `set_eye`, `finish` (per-pixel outline strengths) |
| `remake_v3_cs1.py` | v3 clear spring batch 1 (approved pilot): redbreast sunfish 40x30, pike cichlid 48x22, pintado 64x22 |
| `remake_v3_cs2.py` | v3 clear spring batch 2 (approved 25 Nov): buenos aires tetra, moenkhausia bonita, yellowtail lambari, coastal / ironcolor shiner, tidewater silverside; `streak()` tail streak, `eye_top()` red-topped iris |
| `remake_v3_cs3..cs8.py` | v3 clear spring batches 3-8: killifish (cs3, `rows()` mark rows), cichlids / sunfish (cs4, `bar()`), long characins (cs5, `spot()`), big fish (cs6, pacu traced with `shapes.outline()`, `jaw()`), bottom fish (cs7, 2 rows, traced torsos, `amp()` idle), non-fish (cs8: crayfish, crab 3 rows, turtles = traced shell + hand-placed head / limb pixel clusters via `pixmap()`, snail) |
| `remake_v3_fs1.py` .. `fs7.py`, `salamander.py`, `remake_v3_fs6b.py` | forest stream v3 batches; `salamander.py` = a body swept along a curved spine (study for the aquatic salamanders, superseded by the Aseprite drawings) |
| `remake_v3_ms1.py` .. `ms5.py`, `remake_v3_ms7.py` | marsh swamp v3 batches; `ms5.ripple()` = eels swim with a rippling fin fold on a static body; `ms7` crabs = a generalised front-on `crab()`, turtles = `cs8.crawl_turtle` |
| `amphib_ms.py`, `sal_fix_fs.py` | salamanders / newts as hand-placed layer grids (Tail / Crest / Body / Markings / Legs / Gills / Head_Details), `thick()` deepens a body 1 px, `lift()` moves details without stretching; `sal_fix_fs.py` regenerates Khoi's fs hellbender / mudpuppy grids in `build_salamanders.lua` |
| `paired.py` | paired-fins pass for every v3 fish: drops fins that draw 0 px, grows pelvics to >= 3-4 px, adds the species' missing pelvic / anal, adds a visible pectoral on fish >= 40 px (blade under the belly on slim fish, wedge over the flank on deep ones); `PAIRED_OFF=1` rebuilds the look before this pass |
| `stylecheck.py` | the automatic check of `creature_style_standard.md`: HARD (layout, cycle, motion, size) and FLAG lines, `--refs`, `--counter`, `--budget`, `--ref-table` |
| `remake_board.py` | preview tiles old \| new \| ref on the biome water |
| `refgrid.py` | a frame as a symbol grid + every colour's L / a / b: the tool for studying the refs pixel by pixel |
| `shapecheck.py` | body length / depth, deepest point, canvas fill, fin share, height profile - compare with the refs |
| `pfdraw.py` | `Creature` (profile, body / marks dicts, outline, eye, render with `ol_cols`, `fins_v2` hook), v1 shading (`shade`, `shade_smooth`), v1 fins (`span_fin`, `tail_fin`), `texture`, `darken_lab`, `sheet` |
| `marks.barbel_lines` | catfish barbels as lines that trail back / hang down from given roots (keep the head 3+ px off the canvas edge) |
| `finkit.py`, `refin.py`, `rf_cs.py`, `rf_fs.py`, `marks.py` | v1 fins (`caudal`, `edge_fin`, `adipose`, `pectoral_over`, `ray_fin`), the v1 re-fin pass, mark helpers (`barbels`, `ringed_spots`, `vermiculate`, `crosshatch`, `pale_spots`) |
| `sp_a.py`..`sp_e.py`, `cs_fix.py`, `fs_a.py`..`fs_d.py`, `fx_extra.py`, `ms_a.py`..`ms_c.py` | v1 species modules behind the installed cs / fs / ms sheets (rebuild them exactly with the default build settings) |
| `build.py <biome> <modules..>` | builds into `_out/` + an old-vs-new board. `PFD_SNOUT` / `PFD_MONO` (default 0) only for experiments |
| `checks.py`, `gifs.py`, `compare_refs.py`, `bandscore.py` | size / rows / floor / motion checks; GIFs; module vs refs board; rough banding count (judge by eye) |
| `water_band.py`, `props_tone.py` | environment fit: darken the water's fish band, re-tone props and ground |
| `install_aseprite.lua` | rebuild `.aseprite` files and verify 0 pixel mismatches (Aseprite MCP) |

Never hand-edit an installed PNG: fix the species code and rebuild.

## Review lessons (Khoi)
- Written rules drifted from the real pixels: measure the references, and per species, not as an average.
- v1 bodies were too round and too big (crucian 22 px deep, perch length / depth 2.0 against a real ~3.3): use real proportions.
- Hard zone shading gave 3 flat colour bands; a fully smooth gradient looked airbrushed; many colours faking light looked rough
  ("thô"): bw uses one ramp per material, a 1 row top rim and a few belly rows - nothing else.
- Random texture noise reads as rough canvas next to bw; a pattern must be designed (scale arcs, bars, spots).
- A shadow that starts at a different row in neighbour columns leaves light pixels between dark ones (creek chub): tie the shadow to
  the stripe above it, smooth its thickness over neighbour columns.
- Snouts must narrow; a vertical head wall reads as a cut mouth (crucian, pacu, tench, creek chub).
- Fins: an old checker of rays, no defined edge, too large, too blunt, or the same as the water's lightness all read wrong; slim
  blades, spine points, coloured leading edges and rims, chosen per species from many refs, read right.
- Do not shade the upper back heavily next to the dorsal fin; one light rim row is what bw does.
- Check the real anatomy before drawing a fin (FishBase / photos): the swamp eel has no paired fins and one confluent, rayless,
  smooth skin fold round a pointed tail - separate rippling folds made it read as a stick. Barbels must have room in the canvas.
- Thin crab legs and a shell floating on a snail foot were rejected; all crab / snail rows must be present and moving.
- Too-black strokes read harsh; outlines follow the body colour (top warm dark, bottom darkest ramp tone).
- ROWS: move sheets have 2 rows (move, idle) and crabs 3 (move, idle, wave) - benthic_base.gd / crab_scurrier.gd play them by row.
  A batch once shipped 1-row move sheets because `checks.py` passed species without an installed sheet in its root; it now fails
  them (new species go in the module's NEW_SPECIES) and requires >= 2 rows for move sheets.  Idle: feet planted, fins / gills /
  antennae / tentacles still move; wave: claws raised and alternating.
- `pal.ramp` default tones were not monotonic below L0 52 (tone 3 = L0-38 went darker than tone 4 = 14, a near-black belly row).
  Fixed: below L0 52 the default compresses the same shape between L0 and the last tone; a rebuild of every v2 module changed only
  the four sheets that used it (black bullhead, european eel, wels catfish, tench back), which were reinstalled.
- Axolotl gills read from the side as a crown of three feathered rami over the head / flank, not as antennae above it; its fin is one
  continuous fold.  Non-fish need their own body module (benthic.py): fish torsos and 1 px sticks made frogs / newts look wrong.
- The frog (Hoplobatrachus rugulosus) did not fit an aquarium of fish: replaced by the clown featherback.
- Softshell turtle: tuning procedural shapes (lens shell, polygon paddles, disc-chain neck) went round in circles - limbs read
  as sticks or boots.  Drawing it by hand as pixel grids (`handpix.py`) fixed it in two passes.  Rules: limbs keep ONE shape and
  pixel count and only tilt between frames; no outline on small limbs (lit top / dark underside instead); no pale claw dots;
  the neck must sit on a visible plastron.  When geometry fails twice, switch to hand grids.
- Mouth / jaw lines on the snout (featherback, snook) hid the eye or looked like a scar: leave them out at this size.  A dark
  lateral stripe must stop before the eye, and the eye gets a pale ring.
- cs: top and bottom outline colours differing opened the mouth tip; near-black bottom outlines looked harsh on bright water.
  One soft outline colour all round (`remake_cs1.soft_ol`).
- Mouths: a normal fish's mouth / snout tip is at most 3 px tall (deep-sea oddities aside); square wide snouts looked wrong
  (chanchito, curimbata, sunfish, bass, mullet).  Call `narrow_mouth(cr, 3)` right after `body()`.
- Crabs: Khoi likes the cs pantanal crab (sp_d) - reuse its recipe (`crab_front.py`) rather than inventing a new one.  On dark water
  (ms L33) legs must be lighter than the water with a dark under-row or they vanish.
- Noble crayfish and european pond turtle: the remakes were worse than the earlier sheets, reverted.
- Piracanjuba and golden dorado first came out with the same body / fin layout and only different colours - a template, which the
  rules forbid.  Related species still differ in shape: Brycon deep, arched, small blunt head, long-based anal, moderate fork;
  Salminus torpedo, long pointed head, thick peduncle, tall mid dorsal, short anal, deep fork.  Compare proportions before colours.
- Barbels drawn with `barbel_lines` can break into dots (the sway offsets rows); for short barbels place the pixels by hand.

## v1 (the earlier pass, still behind most installed cs / fs / ms sheets)
Photos first; capability check before drawing; `shape()` points, `shade()` / `shade_smooth()` zones, `texture()`, marks, finkit
fins (`refin.py` for cs / fs); `build.py`, `checks.py`, `gifs.py`, `compare_refs.py`; preview; install as above. Colour strategy per
biome: pf complementary, bw analogous with value separation, ac muted with one warm signature; cs "warm ac" with the fish band
lowered to L 52; fs natural colours with the fish band lowered to 40.6 and props re-toned (`803f85fa`). Superseded by v2 for
every species that gets redone.

## Non-fish animals (v1 notes, to be revisited in v2)
- **Crabs** (front view, 3 rows `move` / `idle` / `wave`): 4 legs per side, 2 px thick upper segments, tips 1 px, feet 2-3 px apart,
  front / back legs in two alternating tones; claws in front of the lower carapace with a dark ring and dark fingertips; `wave`
  moves only the claws; `idle` lifts the eye stalks and opens the fingers.
- **Snails**: the shell rests on the foot, neck / head out of the aperture, operculum on the rear foot; the foot front creeps 1 px
  in `move`, tentacles move in `idle`.
- **Turtles**: shell and head are two `Creature`s composited; legs are 2-px lines stepping in `move`; the head nods in `idle`.
- **Crayfish**: carapace + segmented abdomen in one profile, 4 walking legs drawn one by one, slender claws forward, long antennae.
- **Flatfish**: lying on the floor, eyed side up, both eyes close together, fringe fins ripple.
- Motion for every sheet: body identical in all 4 frames (A-B-A-C), tail bend + fin flutter only; every row must move.

## Fin rays stay with the fin (Khoi, 27 Nov 2026)
- Rays, spots, bands and the tip colour of a fin are fixed by frame 0 (the rest pose): `pal.fins_v2` caches each fin's ray
  direction and length, and a bending tail (`finpoly.tail` returns `shear`) carries its pattern with the lobes. A 1 px
  swing moves only the tip. Never draw a fin pattern in screen space that ignores the fin's motion.
- `paired()` decides pelvic and pectoral once per fish (frame 0) - no fin that hangs under the belly in one frame and
  lies on the flank in the next.
- Check every batch with `flickcheck.py <sheets>` (inner fin pixels that change colour frame to frame): aim under ~0.15.

## Duplicate / look-alike check (Khoi, 27 Nov 2026)
- Before showing a batch board run `python3 .agents/tools/handdraw/spritesig.py --only <prefix>_ --board <png>`: it compares
  the new sheets with EVERY sheet in the game (and the pending ones) by signature - exact hash, true-size silhouette + thin
  parts (legs / fins / tail), a colour-blind pattern hash, a colour grid - all pairs at once, cached (re-runs < 0.1 s).
- EXACT / COPY must never ship. BUILD (same body and the same thin parts at true size, recoloured) breaks "do not copy another
  species' build": redraw it unless the two are near-identical twins in life and Khoi agrees. LOOK: show it on the board.
- It also lists the same binomial in two biome READMEs or the same species stem in two biomes.

## Soft bodies: tentacle.py (Khoi, 27 Nov 2026)
- Octopus, dumbo octopus, squid / cuttlefish arms are built on `.agents/tools/handdraw/tentacle.py`, not hand-placed lines (the
  first deep-sea octopus redo read as sticks on a ball, the second grew TWO HEADS from leaning on a top-down photo).
  `Soft(W, H, mats)`: `shape` (ONE closed body - the mantle runs into the head, lit over its own box), `warts` (scattered,
  seeded - a grid reads as a pattern), `arm` (a soft tapering tube with a lit top, a darker underside and sucker specks, ending
  in a hand-made pixel COIL from `COILS`, oriented by the arm's end direction and the side it rolls to), `web`, `eye` (big=True:
  the 2x2 black deep-sea eye with a glint and a pale rim), `blob`; parts drawn later sit in front and shade what they cover;
  `sway` gives the A-B-A-C arm motion (the body never moves; floor arms keep their tips down).
- Work from SIDE-VIEW photos (refs `Claude outputs/pipeline_study/refs_octo/`: granv_04, gran_21, gran_22, bathy_23); a top-down
  photo misleads the build.
- First user: sp deep-sea octopus (Graneledone) - its own build, no longer the uc octopus frame.

## Old refs in the current look: recolor.py (28 Nov 2026)
pf / bw / ac were recoloured, silhouettes kept pixel for pixel (Khoi: "only the colouring"): `.agents/tools/handdraw/recolor.py`.
It takes out the old dark belly (only below v 0.6, only where it darkens, never past the column's flank colour, one lift per
old colour per row), adds the v3 net profile, pulls the value range 0.78 toward the body median, saturation x1.2 (Khoi: "ruc mau
hon"), house outline (finish), v3 fins from each pixel's own old RGBA, snaps to a palette no bigger than the old one, removes the
old mouth dash (and the jaw lines listed in MOUTH_EXTRA / MOUTH_CUT).  Guards: alpha mask = the old one, a pixel still in the old
sheet stays still in the new one, frame 2 = frame 0.  Originals: `handdraw/src/<name>_src.png`.  See-through bodies get a tone pass only.
Exceptions redrawn instead: bw_freshwater_stingray (remake_v3_bw2.py, side view like the other rays); crustaceans next.
Crustaceans of pf / bw / ac redrawn 28 Nov 2026 (`remake_v3_crus1.py`, own builds on prawn() / a front-on crab / a new side-view
`amphipod()`): amano, crystal red, ghost shrimp, wood shrimp (Atya: brown filter fans joined under the head, a huge spiny 3rd leg),
amazon crab, blue Baikal amphipod, giant spiny amphipod (solid thorn spines).  Photos in `Claude outputs/pipeline_study/refs_crus/`.

## Real proportions first (Khoi, 28 Nov 2026, on the ap giant gourami)
Every species must read as the real animal.  Before building, read off its photos (side view): WHERE the body is deepest (body()
`m`: 0 tail .. 1 head - most fish are deepest at or behind the middle, not at the head), the head size and how it tapers to the
snout (`a_head`, `snout`, snout tip <= 3 px), the back / belly curves.  Do not keep a template's big blunt head.  And no light
horizontal band along the body (a lighter flank band or belly band reads as a gloss streak): one even body material, the house
volume and the species' own marks only.

### Measure, don't guess; keep the body level (Khoi, 28 Nov 2026, on the ap tiger perch, the group A/B proportion fixes)
- Trace the outline from ONE good side-view photo laid on a grid (mirror it to face right): read the top and bottom of the body
  at u = 0, 0.1 .. 1 and the snout / eye heights, then convert to px.  An eyeballed lens shape is not the species (the first tiger
  perch was an oval with a mid snout; the real one has a low snout, a straight steep forehead, a high back and an abrupt rear).
- Keep the fish LEVEL in the frame: the snout sits near the axis of the caudal peduncle and the belly is deepest at or behind
  the middle.  A low snout plus a belly deepest at the front reads as a fish diving nose-down, even when each line matches the
  photo - lift the head until it swims flat.
- After building, run proportion_audit.py on the new sheets (deepest point m, head fullness hf, gloss) and compare with the
  photo before showing the board.


### Why the rift lake fixes happened (Khoi, 28 Nov 2026: frontosa, emperor cichlid, Pundamilia, zebra obliquidens)
- **A word is not a shape.** "Nuchal hump" was drawn as a bump ABOVE the back line; in the photo the frontosa's forehead bulges
  forward over the mouth and never rises above the back.  When a feature is named in a description (hump, hood, beak, crest),
  find WHERE it sits on the photo before drawing it.
- **Batch speed is no excuse to skip the grid.** rl2-rl8 were drawn from memory with one reused cichlid profile (deepest at 0.5,
  same u-stops); the emperor cichlid came out a blunt tube while the photo shows a wedge (flat belly, long low head, deepest
  toward the tail).  Every species gets its own grid trace from its own photo, also when many batches are built at once; the
  docstring names the photo it was traced from.
- **Colour comes from the photo on the board, not from memory.** Pundamilia got a red back and egg-spots and the zebra obliquidens
  a red gill mark that the reference photos do not show.  Use the colours of the photo beside the sprite; if another morph
  (a breeding male) is wanted, use a photo of that morph and say so.  Add no mark the photo does not have.
- **Read the board critically before sending:** sprite and photo side by side - silhouette, where the body is deepest, head
  shape, colours - and fix what differs before Khoi has to point it out.

## Rocky river fixes (Khoi 28 Nov 2026)
- The back colour runs over the head to the snout. A fill split by v alone (`v < 0.3`) leaves the top of the head in the flank
  colour, so every silver fish got the same pale "silver forehead". Widen the back band toward the snout (`rr_common.hd(u)`).
- A photo of a bent fish (held, tail hanging) gives a curved trace even after removing the tilt. Measure the depth along the body
  from it, but draw the axis straight; never copy the bend into the sprite.

## Muddy river fixes (Khoi 28 Nov 2026)
- A colour zone (red belly, pale throat) must not end in a VERTICAL CUT where a `u >` test stops it. Taper it: the zone's v limit
  rises toward its end so it runs out along the body edge (piranha red belly).
- A body pattern (spots, bars, lace, mottling) must not cover only the upper half and leave the lower body bare when the photo
  shows it running down to the belly (Khoi 28 Nov correction). Check: `Claude outputs/pipeline_study/pattern_check/zonecheck.py`
  (CUT / BELLY = vertical zone cuts, HALF = pattern on the upper flank only). Old wording: marks cover the whole flank; do not stop them
  at a fixed v line on the upper body.
- A catfish snout is blunt; anything that looks like a point in front of the head is the barbels - draw them sweeping back (and
  over the head when the photo shows it), not as part of the outline. Fin tips take the photo's tint (Hemibagrus red tips).
- Measuring on a 20 px grid over a tilted photo and converting by hand gave wrong shapes (16 muddy river species redone, Khoi 28
  Nov). Use `Claude outputs/pipeline_study/straight.py`: it rotates the photo so tail-to-snout is level, scales it to the sprite
  frame and draws a grid of 1 sprite px with the sprite's outline over it. Read the outline off that, then rebuild and check the
  magenta outline sits on the fish. Look at 4-6 photos per species first and write down its features (eye position, where the
  dorsal sits, where the body is deepest, pattern) before drawing.

## Koi pond fixes (Khoi, 28 Nov 2026): pick the module that can make the trait, or build one
- Long flowing fins (butterfly koi, fancy goldfish, veiltails) use `flowfin.py`, never finpoly triangles:
  `veil_tail` (twin lobes, `tip='round'` for Bristol/rounded lobes, `tip='point'` for trailing streamers), `sail` (dorsal / anal with a
  trailing pennant), `paddle` (long pelvics / pectorals hanging back and down). Colour them with `kp_common.fin_fx` (pale rim, rays
  from the root, alpha fading to the tip).
- Deep goldfish draw their own low pectoral (`ff.paddle` at u~0.8, below the chest) with `paired(..., pect=False)`; the default fan
  lies on the flank and reads as a pale blotch on red / black bodies.
- Big scales (carp, ryukin, black moor) with `kp_common.carp_scales` marked with `dk` (rear-rim arc dark, centre lit) so the body
  shading stays; never a fixed-colour scale grid (it reads as a checker).
- Pearlscale beads with `pearls` (bead dk +3, shadow dk -1), not white polka dots.
- Hoods (oranda / ranchu) are part of the body: `raise_top` makes one smooth dome (unimodal, 1 px steps, flat crown >= 3 px, no spikes);
  the lumps go inside with `hood_texture`, and the hood colour fades into the body over a 2-3 px band.
- Calico / koi patches: `ragged(blob(...))` so the patch rim is broken and never a straight vertical edge.
- Round-bodied species (fancy goldfish, carp, koi) are built with `roundbody.round_body`, not `outline()` knots: a quad superellipse
  (exponents >= 2, so no straight facets) fitted to photo traces (rembg mask + hand-marked fin bases, tools in
  `Claude outputs/pipeline_study/round/`), the rear tapering through a concave throat into the peduncle, the mouth <= 3 px.
  Few knots + pchip give diamonds / octagons. Fit data: `.agents/tools/handdraw/data/body_shapes.json` (Khoi, 28 Nov 2026).
- Fancy goldfish are drawn BY HAND like a pixel artist (batches/kp_art.py, Khoi 29 Nov 2026): over the photo pixelised to the sprite
  size (pipeline_study/round/underlay.py), the silhouette written column by column with clean arcs (runs lengthen toward the flat
  of a curve; S-curves = long runs at both ends, short in the steep middle; no long 1-1-1 diagonals, which read as facets), colour
  zones and marks by hand, fins as hand-placed polygons whose tips move per frame. House rendering (Vol, outline, fins_v2) keeps the
  style. The belly rounds off and LIFTS before the tail: leave a narrow 4-6 px peduncle; the anal fins hang under the rear belly,
  clear of the tail's lower lobe; tails are broad fans (lobes 5-7 px wide), ventral fins rounded fans, never sticks.
- Goldfish breeds (Khoi's brief, 29 Nov 2026; batches/kp_breeds.py): identity from silhouette, proportions, head and fins, not colour.
  Ryukin: short deep ball, a prominent hump with the nape dropping onto a small low slightly pointed head, narrow peduncle, broad
  double fan (distinct lobes, V notch). Ranchu: NO dorsal, one continuous back arch, deep compact body, blunt head with the wen in the
  silhouette, short double tail held down, rounded pelvic / anal fins on the underside. Black moor: deep egg, a 5 px telescope eye
  dome standing above the head line (readable at 1x), flowing double fan. Oranda: wen dome over the upper head, rounded deep body,
  dorsal, long drooping double tail. Same 48x32 frame and density for all; no body silhouette reused; caudal and pectoral fins
  animate in opposite phase (A-B-A-C kept); restrained house shading, no texture noise.
- Fin anatomy (Khoi, goldfish round 2, 29 Nov 2026; batches/kp_breeds2.py): every fin drawn for its own anatomy, never one generic
  polygon. Caudal: ONE connected fin whose base wraps the peduncle end, two lobes with convex outer contours and a V notch in the
  trailing edge. Dorsal: a broad base, a rounded leading edge and crest, a short pennant - no rigid triangle. Pectoral: a small swept
  fan rooted right behind the gill on the low flank (painted over the body, the rear part below the belly line), animated opposite to
  the tail. Pelvic: small, under the chest, swept back. Anal: on the posterior underside, swept back, clear of pelvic and caudal.
  Nothing hangs straight down (it reads as a leg). Validate on a sheet with body / full silhouettes, frames, 1x / 2x and fin close-ups;
  passing the automated checks is not acceptance.

## Goldfish benchmark (Khoi, 29 Nov 2026)
- The approved Oranda R3 (`Claude outputs/pipeline_study/round/oranda_r3/`) is the ART-STYLE benchmark for every goldfish breed: hand-painted pixel by pixel, house palette, house outline rule, fins drawn row by row with hand-placed rays and tones by distance from the fin root. Do not use Vol or pal.fins_v2 for these breeds.
- It is a style benchmark, NOT a body template: each breed gets its own hand-designed body and fins.
- Do one breed at a time. For each: body-only silhouette, full silhouette, native 1x, enlarged preview, 4 frames. Keep outputs out of production until Khoi approves.
- Never go back to the geometric look: no straight-slope (diamond) outlines, no red/white bands with a dark stripe along the edge, no red block at a fin root.
- Bend the tail by sampling backwards (destination -> source) so the bent tail has no holes; the peduncle never moves.
- Each breed keeps its game colours (sample them from the round-2 sprite of that breed): e.g. ranchu = gold body, pale belly, red wen - never the white oranda body.
- Do not leave a snout stubby: the head runs on into a short tapered snout (2-3 px past the eye) with the mouth at its tip (Khoi, black moor R3).
- Butterfly koi fins are FRINGED (vay tua): the membranes end early and their free edges break into separate fine streamers that trail and wave, fading to almost clear (Khoi, 29 Nov).
- Longfin fins (butterfly koi) are continuous membranes - edge + membrane + a few restrained rays - long, curved and tapering; never detached threads, combs or spikes. Membranes bend (displacement grows from the root), never translate whole.
- Longfin / butterfly koi proportions (Kloubec judging guide): the pectorals stand off the body on a visible SHOULDER and are the signature fin; the tail is about as long as the pectorals (not much longer); the dorsal is long and low and starts just behind the shoulder; pelvic and anal stay compact. Design the fin system as one structure, never fin by fin.
- NO back highlight of any kind (Khoi, 29 Nov, reminded): no lit row or sheen lens along the back, no lit row on a colour patch (red/orange), no lighter top row - the back is the flank colour, only the belly darkens in steps. Check every new sprite for it before showing it.

## Fin set must match the real species (Khoi, 29 Nov 2026 - payara anal drawn as a thin strip instead of its fan)
- Every fish gets the fins its species really has, with the real shape: adipose on characins (tetras, piranhas, pacus,
  leporinus, hemiodus...), salmonids, graylings, whitefish, smelts and most catfish (corydoras, plecos, bagrids, pimelodids);
  a fan or long anal where the species has one (payara, gouramis, arowanas, golomyanka, walking catfish); two separate dorsals
  where they are separate (gobies, sleepers, silversides, rainbowfish, percids, sculpins with a notch); three dorsals on cods;
  no pelvic fins on species that lack them (Channa bleheri, puffers, porcupinefish, knifefish, eels).
- Before showing any new or redrawn fish: add it to .agents/tools/handdraw/data/fin_expect_src.txt, run
  data/build_fin_expect.py, then `python fincheck.py "<sheet>" --expect`, and look at every flag yourself (the checker cannot read
  glass bodies or opaque fins).  Fins added to finished sheets are logged in data/fin_patches.json (finpatch.py).
