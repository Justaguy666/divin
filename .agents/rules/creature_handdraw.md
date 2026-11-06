---
description: Hand-drawing creature sheets in the pf / bw / ac style with the code in .agents/tools/handdraw (used for all 40 clear spring and 42 forest stream creatures, Nov 2026) - photos first, the measured style recipe, per-biome colour strategy, non-fish animals, previews, checks, install and commit, plus the review lessons from Khoi.
trigger: "When redrawing or adding creatures by hand in the reference style (pf / bw / ac look) - e.g. clear spring species, or another biome restyled the same way; when Khoi says creatures look unlike pf / bw / ac; when continuing that work."
---

# Hand-drawn creatures (pf / bw / ac style)

The pf / bw / ac creatures are the accepted references and are never restyled. This process reproduces their look by drawing
every species in code, pixel by pixel, from photos of the real animal. It replaced the generator look in clear spring
(commits `03bf90c3`, `d04962ae`, `5b7fb0e7`, `fffef65a`, `677d70d7`). Sheet layout and the base rules stay in
`pixel_art_guidelines.md`; the generator process stays in `creature_workflow.md`.

## Tools (`.agents/tools/handdraw/`)
| File | What it does |
|---|---|
| `hd_paths.py` | paths: project root (`DIVIN_ROOT`, default the repo), `_out/` for built sheets, `_preview/` for review images |
| `pfdraw.py` | the drawing library: `Creature` (column profile, zone shading, marks, outline, eye), old plain fins (`span_fin`, `tail_fin`), `texture`, `darken_lab`, `sheet`; `render` also takes per-pixel (`pxc`) fins |
| `pfdraw.shade_smooth` | continuous Lab ramp between colour keyframes, quantised to `SMOOTH_STEPS` (9, env `PFD_STEPS`) pixel-art tone steps; `shade()` delegates to it when `SMOOTH_ALL` is set |
| `finkit.py` | ray-built fins (Nov 2026): `caudal` (forked / emarginate / truncate / rounded / fan / lyre / pointed / sword tails), `edge_fin` (dorsal / anal / pelvic, `spiny=True` for gap-between-spines fins), `adipose`, `pectoral_over`, `ray_fin` (rays, translucent membrane, `band` / `spots` / `bars` / `tip` / `rim`) |
| `refin.py`, `rf_cs.py`, `rf_fs.py` | re-fin pass: runs a species function unchanged, captures its body and old fin geometry, rebuilds the fins as ray fins from a per-species `SPEC` (tail shape, spiny front dorsal, adipose, spots / bars, midline); body pixels stay identical |
| `marks.py` | feature helpers: `ringed_spots`, `vermiculate`, `barbels` (fan out from a root on the body), `crosshatch`, `pale_spots` |
| `fs_a.py` .. `fs_d.py`, `fx_extra.py` | the 42 forest stream species (same function / `SPECIES` layout); `fx_extra` holds the hand-built lamprey and sculpin fins |
| `ms_a.py` .. `ms_c.py` | the marsh swamp fish (batches 1-3; crawlers / bottom fish to follow), same layout; they call `shade_smooth` directly |
| `sp_a.py` .. `sp_e.py` | the 40 clear spring species, one function each (`f` = frame 0-3; crawlers also `mode` = move / idle / wave) and a `SPECIES` table `{file name: (fn, w, h, rows)}` |
| `cs_fix.py` | the 14 clear spring fish re-shaded with `shade_smooth` and reshaped heads (`refin.SMOOTH` lists them; `refin` switches `pfdraw.SMOOTH_ALL` per species) |
| `bandscore.py` | rough count of big vertical tone steps per column; noisy (textures add steps), so always judge banding by eye |
| `build.py <biome> <modules..>` | builds the sheets into `_out/` and an old-vs-new board |
| `checks.py <biome> <module>` | size = installed sheet, rows, floor contact, static body, motion in every row |
| `gifs.py <biome> <prefix> <module>` | old-vs-new GIF, tank GIF (runtime flip and pitch simulated), one close-up GIF per species |
| `compare_refs.py <biome> <prefix> <module>` | the module's species under pf / bw / ac exemplars, each on its own water |
| `water_band.py`, `props_tone.py` | environment fit: darken the water's fish band, re-tone props and ground to it |
| `install_aseprite.lua` | rebuild `.aseprite` files (one tag per row) and verify 0 pixel mismatches; run through the Aseprite MCP |

Rebuilding the installed clear spring sheets with `build.py` reproduces them exactly; keep it that way (fix species code, then
rebuild, never hand-edit a PNG).

## Steps for a batch (10 species)
1. **Photos first.** Get each species' Wikipedia image (`action=query&prop=pageimages`) and, if missing, a Commons search
   (`generator=search`, `filetype:bitmap`); show them as one grid in the built-in browser and look at it. Note body colour,
   value from back to belly, markings, head shape, fin positions and colours. Say so when no photo of the exact species exists.
2. Read the species row in the biome README and look at the old sheet (size and rows are kept).
2b. **Capability check before drawing.** Read the photos for every feature the species has (fin shapes and positions, fin
   count, barbels, spines, crests, pectoral shape, tail type, body patterns). For each one check that `pfdraw.py` / `finkit.py`
   / the species helpers can already draw it; if a feature has never been drawn before, build a new module or helper first
   (and add it to the table above) instead of forcing it with the closest existing tool. Fin positions follow the anatomy:
   head is high x; pelvics sit under the dorsal origin or ahead of it, the anal fin behind them toward the tail; pike-like
   fish (muskellunge, gar) have dorsal and anal far back and opposite each other; perch / sunfish / bass have the spiny dorsal
   toward the head and the soft dorsal behind it; killifish dorsal and anal sit far back.
3. Draw: `shape()` points, `shade()` zones, `texture()`, marks, `eye`, fins, extras (barbels, legs, claws). Batch module = 10
   functions + `SPECIES`.
4. `build.py`, `checks.py` (0 problems), `gifs.py`, `compare_refs.py`; send the photo grid, the reference board, the old-vs-new GIF
   and the tank GIF. Wait for "ok"; fix what Khoi names and resend only what changed.
5. Install: copy the PNGs over the old ones (same names and sizes, so scenes are untouched), run `install_aseprite.lua`, commit
   (conventional commit, no Co-Authored-By / Claude-Session lines; VM identity `git -c user.name=KoinGame -c user.email=obezet12@gmail.com`),
   then remind: Project -> Reload Current Project -> Don't Save.

## Style recipe (measured on the pf / bw / ac pixels, Nov 2026)
- **Volume is a dome, not countershading**: outline row dark (L ~30), upper-middle flank brightest (52-55), then darker toward
  the belly (~41) and the bottom outline darkest (~20). A white belly is still darker than the upper flank in the sprite.
  `shade()` default light curve does this.
- **Outline = the adjacent body colour, darker**: same hue, about 32 L darker, chroma kept on the top edge and x0.6-0.9 below;
  only 5-14 % of outline pixels are near-black. `darken_lab` on the pixel 1-2 px inside. Never one outline colour for the fish.
- **Thin marks are never black**: 1-px lines and dots are the body colour 12-26 L darker (`mark_rel`). Only big blotches (2x2 and
  up: eye bars, caudal spots, ocelli) go 34-58 darker, still tinted.
- **Fins** (measured on all pf / bw / ac swimmers vs the first cs / fs fins): edge only +3..+6 L lighter than the inside (a third of
  species have a darker edge), alpha 165-205 average with ~30 levels, fins 27-31 % of the sprite, visible rays, spots, bands and
  coloured tips inside. A uniform pale 1-px rim (+38 L) and flat alpha ~223 made the first cs / fs fins look alike and plain: do not
  use the old `tail_fin` / `dfin` for new species. Build every fin with `finkit` (rays darker, membrane lighter and more translucent;
  a rim only as a signature colour on the tip band). Vary the shape per species: tail kind from the photo (forked shiners and
  characins, emarginate sunfish and bass, fan darters, rounded killifish / mudminnow / gar, truncate perch), spiny front dorsal
  separated from the soft dorsal on perch / sunfish / bass / darters, adipose on characins and catfish, tall sail on molly,
  coloured pelvic lead on sunfish, midline stripe on dorado, spots / bars crossing tail and dorsal where the photo has them.
- **Fine texture** like ac: 1-2 px value specks, fixed in every frame (`texture`, dens 8-14 on big bodies). No 1-px checkerboards,
  no evenly spaced dot grids (stagger rows, step 3).
- **One colour family per body** when the photo shows one (pacu): build the zones as a smooth ramp, not three bands.
- Targets per sprite: 50-130 colours in frame 0, fin share 15-35 %, outline about -28 vs body.
- **Motion**: body identical in all 4 frames (A-B-A-C); tail bend + fin flutter only. Every row must move (an idle row of
  identical frames was rejected): eyes, antennae, claws, fins.

## Colour strategy per biome
Pick one strategy from the water and keep it for the whole roster.
- pf: complementary - saturated reds / oranges / blues on green water, a contrasting pair inside each fish, coloured fin rims.
- bw: analogous - browns / ambers like the tea water, separated by value (+17 L) and bold graphic patterns, one cool accent.
- ac: muted warm-neutral bodies on cool blue water, one saturated warm signature per species, dense texture.
- cs (chosen): "warm ac" - natural photo colours, one warm signature each (red fins, gold, orange breast, yellow tail), showy
  species pf-like. The water fish band was lowered from L 65 to 52 so bodies sit at or above the water value (refs: 70-85 % of
  creatures brighter than their water; cs had 2 %).
- fs (chosen): same natural-colour approach with ray-fin variety; fish band lowered from L 52.6 to 40.6 (`water_band.py forest_stream fs 0.98 0.68 0.61 1.15`, 14 % -> 60 % of creatures brighter than the water), props x0.82 / tiles x0.84 lightness via `props_tone.py forest_stream` (`803f85fa`). Rules kept from fs review: no straight mouth-line marks at the right edge, eyes must read clearly, fins follow anatomy (head = high x).

## Non-fish animals
- **Crabs** (front view, 3 rows `move` / `idle` / `wave`): 4 legs per side, 2 px thick upper segments, tips 1 px, feet 2-3 px apart,
  front / back legs in two alternating tones so they never merge; claws in front of the lower carapace with a dark ring and dark
  fingertips; `wave` moves only the claws; `idle` lifts the eye stalks and opens the fingers.
- **Snails**: the shell rests on the foot and the neck / head come out of the aperture; operculum on the rear foot; the foot front
  creeps 1 px in `move`, tentacles move in `idle`.
- **Turtles**: shell and head are two `Creature`s composited; legs are 2-px lines stepping in `move`; the head nods in `idle`.
- **Crayfish**: carapace + segmented abdomen in one profile, 4 walking legs drawn one by one, slender claws forward, long antennae.
- **Flatfish**: lying on the floor, eyed side up, both eyes close together with the same 2-px core, fringe fins ripple.

## Review lessons (Khoi)
- Written rules drifted from the real pixels; measure the references instead of trusting a summary.
- Too-black strokes and outlines read harsh; follow the adjacent colour.
- A body split into 3 colour bands when the animal is one colour is wrong (pacu).
- Fins looked alike and plain next to pf / bw / ac (pale rim, same V tail, small triangle dorsal): fixed with the finkit ray fins (Nov 2026, `refin.py` re-fins the cs / fs fish).
- Thin crab legs and a shell floating on a snail foot were rejected; the 3 crab rows and 2 snail rows must all be present and moving.
- Deep, one-colour bodies (crucian, golden shiner, mandarin, pacu, sunfish) came out as 3 flat horizontal colour bands with hard `shade()` zones: use `shade_smooth` (2-4 keyframes + back hold), never 3 hard zones, and check the result by eye next to bw (Nov 2026).
- A fully continuous gradient (no steps) looks airbrushed next to bw: keep the 9-step quantised ramp so tone changes read as pixel steps, but not so few steps (5) that bands return.
- Heads need a rounded snout and a lower jaw: end the profile with a stepped curve, not a vertical wall, or the mouth looks deep (crucian carp, pacu, lambari, sunfishes).
- Pale silver fish (pacu, mullet, piraputanga, lambari, silverside) stay a little low in contrast next to bw; keep the back clearly darker than the flank.
- Do not use many different colours on one body to fake light and shadow: shade as in ac / bw / pf (one body hue, value ramp in pixel steps, colour changes only where the animal really has them) (Khoi, Nov 2026).

## Remake v2: the bw way, decided per species (Khoi, 7 Nov 2026)
Rules from Khoi before any species is redone:
- Custom everything per species (shape, ramps, shading, pattern, fins). No template applied to all; a helper is only a tool.
- Fins: decide each fin of each species; if no module can draw what the species needs, write custom code for it.
- Textures / patterns should be varied (scales, bars, spots, sparkle, marbling, stripes...), chosen from the real animal.
- Colour and texture follow art rules (value structure, hue harmony, saturation against the water, focal points).
- Study ac / pf / bw (bw first) species by species; never decide from a median or average. Ask Khoi when still unsure.

What the bw / pf / ac pixels actually do (read pixel by pixel, Nov 2026):
- Palette discipline: one ramp of ~6 tones per material (eartheater 79 66 54 41 24 8 L, festivum 71 60 48 33 20 7), hue held,
  chroma held to ~L40. Patterns reuse ramp tones (arowana scale separators = first shadow tone; pike cichlid spots = 2 darkest)
  or a small ramp of their own. Bodies use 16-52 colours, 8 colours cover 80-96 % of the body. No random noise.
- Outline: lit top / head edge one warm dark (bw #543221), belly edge = darkest tone of the body ramp.
- Back: one rim row under the outline ~10-15 L darker; a real dorsal band only when the species has one (arowana).
- Belly: rows above the bottom outline, one tone per row, thick under the deepest belly and thin at head / tail. Each species
  different (eartheater 3-5 rows to L24, festivum 5-7 rows with 1 px vertical bar lines, discus darkens top AND bottom like a
  disc, pike cichlid darker toward the tail, arowana / diamond let the scale / sparkle pattern run into the shadow). Keep it moderate.
- Saturation against the water: bw natural fish ~ the water chroma and +35..45 L lighter; pf ornamentals up to 2x; ac muted.
  Our water bands: ms L33 C26 h129, cs L49 C21 h-176, fs L53 C37 h146.
- Fins: one membrane colour (+ lighter tip tone); rays as 1 px lines from base to edge - regular (pf congo) or broken (bw
  festivum / eartheater) or none (small ac fins); a defined free edge - light rim (congo), coloured rim (eartheater, ram), soft dark
  rim (festivum) or none; alpha ~165-210, denser at the base and rear, in a few steps. Fin colour follows each species.
Shape (Khoi: shape is part of the style): bodies come from each species' real proportions. A normal fish is 8-15 px deep
(only true disc fish deeper), body length 0.65-0.88 of the canvas, deepest point 0.33-0.55 from the tail, a real peduncle,
a narrowing snout, the back usually arching more than the belly, a clean staircase contour.
Fins, read across all 25 refs (not one fish): dorsal long-low (pike cichlid, eartheater), tall-narrow (diamond, congo), spiny
with points (ram), two-part (boesemani), wrapped round a disc (discus), pushed back to the tail (arowana, burbot); pelvics
narrow 2-3 px blades or 1 px filaments (eartheater, festivum, gourami); tails fan / slim forked lobes / long centre ray (congo) /
heterocercal (sturgeon); coloured rims, pale leading edges (char), spots on fins. Tails ~0.5-0.65 of the body depth long.
Fins must read against the water: dull fins +20..+45 L over it, vivid fins may sit near the water's L but dense (alpha 205-225).
Tools: `pal.py` (ramps, Paint: region / mark / top_rim / belly(below=stripe), palette outlines, `fins_v2` per-fin `fx`: col, tip,
rays lines|sparse|none, every, ray_dl, rim dark|light|colour, lead colour, filament, alpha), `shapes.py` (body(): length, depth,
deepest point, peduncle, snout, top share, curvatures, head drop), `finpoly.py` (edge / spiny / blade / tail polygons, filament),
`remake_b1.py` (batch 1: crucian, golden shiner, tench, perch, pumpkinseed, creek chub, pacu - one design card per species).
Build defaults: PFD_SNOUT=0 and PFD_MONO=0 (experiments only), so older modules still rebuild their installed sheets exactly.
