---
description: Hand-drawing creature sheets in the pf / bw / ac style with the code in .agents/tools/handdraw. Remake v2 (Nov 2026, current): every species decided on its own from photos and from the bw / pf / ac fish studied pixel by pixel - shape, palette, pattern, shading, fins - previewed old | new | ref on its biome water, installed after Khoi's ok. Also the v1 process still behind the installed cs / fs / ms sheets, non-fish animals, install and commit, and Khoi's review lessons.
trigger: "When redrawing or adding creatures by hand in the reference style (pf / bw / ac look); when continuing the remake v2 of marsh swamp / clear spring / forest stream; when Khoi says creatures look unlike pf / bw / ac (shape, colour, shading, fins, texture)."
---

# Hand-drawn creatures (pf / bw / ac style)

The pf / bw / ac creatures are the accepted references and are never restyled. Every other biome is drawn in code, pixel by
pixel, from photos of the real animal, to look like it belongs next to them. Sheet layout and base rules: `pixel_art_guidelines.md`;
the old generator process: `creature_workflow.md`.

Status (7 Nov 2026)
- **Remake v2** (this doc, current): batch 1 installed `4a3ab03f` - ms crucian carp, golden shiner, tench, european perch,
  pumpkinseed; fs creek chub; cs pacu. Next: the other ms fish, then ms crawlers / bottom fish, then cs, then fs.
- **v1** (still installed for every other cs / fs / ms species): the earlier hand-drawn pass (sections "v1" below). Its look was
  rejected in review (rounder / bigger bodies, many-colour gradients, noise texture, plain fins) - redo each species with v2.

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
