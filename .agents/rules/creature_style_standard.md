---
description: The creature style standard (v3, 25 Nov 2026) - what every creature outside pf / bw / ac must be, how it is made and how it is checked before install. Rules, measured reference ranges, the automatic check (stylecheck.py), the review board and the rejected looks.
trigger: "Before drawing, fixing or reviewing any creature sprite; before installing creature sheets; when making creatures for a new biome; when Khoi says a creature looks unlike pf / bw / ac."
---

# Creature style standard (v3)

**Reference.**  The pf, bw and ac creatures are the style: never restyle them.  Every other creature must look like it belongs next
to them.  Approved examples of this standard: clear spring `remake_v3_cs1.py` (redbreast sunfish, pike cichlid, pintado) and
`remake_v3_cs2.py` (buenos aires tetra, moenkhausia bonita, yellowtail lambari, coastal shiner, ironcolor shiner, tidewater
silverside), approved by Khoi on 25 Nov 2026.  How they are drawn: `creature_handdraw.md` (Remake v3); sheet layout and the eye /
mouth basics: `pixel_art_guidelines.md`.  Where the numbers come from: the pf / bw / ac study of 24-25 Nov 2026
(`Claude outputs/pipeline_study/`, value maps and per-species measurements).

**The style in one paragraph.**  A creature is the real animal (shape, fins, barbels, pattern from photos) drawn as one lit mass:
its base colour is the lightest broad area, the lower body darkens row by row toward the belly, colour regions differ in value as
well as hue, a per-pixel outline one shade darker than the body next to it holds it together, fins are lighter than the water and
see-through, and only the fins and barbels move.  Colours are the animal's own, fitted to the biome's water.  Nothing shines.

## 1. Rules (must)

**A. The animal, from photos.**  Look at several side-view photos first (Wikimedia Commons / iNaturalist) and write a design card
at the top of the species function: proportions (length / depth), head and snout, every fin (position, shape, spines vs soft rays,
colour, rim), barbels / filaments, pattern, colours.  Shape, pattern, fins and barbels follow the photos; never take a body or fin
shape from a reference species.  When no module draws what the species needs, build one first: `shapes.body()` always ends in a pointed lens, so a
blunt-headed disc, a flatfish or any odd silhouette is traced off the photos with `shapes.outline(cr, x0, x1, top, bot)` (key
points, smooth monotone curve) - the first pacu came out as a lemon (Khoi, 25 Nov 2026).  The same goes for bottom fish:
`benthic.flat_body()` is a template measured on the pf / bw / ac crawlers (flat belly, chin lift, one hump); use it only
when the species really has that shape (a pencil catfish) - cascarudo, pleco and fat sleeper drawn with it read as odd, generic
shapes and were redone with `outline()` from photos (Khoi, 25 Nov 2026).
Never copy the build of an approved species as a starting point: the bb yabby (built on the fs brook crayfish) and the by brook
silverside (built on the cs tidewater silverside) came out looking like their references and were redone with their own
proportions, head and pattern (Khoi, 26 Nov 2026).  On the board, compare new vs ref: if the silhouettes could be swapped, redo it.
Before showing a batch, also compare it with EVERY approved species of the same kind in the other biomes (all crayfish, all
shrimps, all crabs ...): sharing a builder is fine, sharing an outline or a pose is not (the by red swamp crawfish reused the fs
rusty outline; Khoi 26 Nov).  Exception, Khoi's choice: crabs keep the shared front-on layout of ms7 crab().

**B. Size: moderate.**  The tank holds many fish: small fish body ~22-30 px long (frame 32-36 wide), medium 30-40 (frame 36-48),
showpieces up to a 64 px frame (72 only for a declared showpiece).  pf / bw keep 14-19 of 30 swimmers in <= 34 px frames and none
or few wider than 64 px.  Giant species keep their traits, not their real size.

**C. Volume (the core of the style).**
- The base tone of the main material is the LIGHTEST broad region of the body: it covers the upper half (pf ram / bw eartheater /
  severum: 29-49 % of the body, 2-8 rows deep, not lighter than the upper half).
- **No highlight streak, no light patch.**  No thin band or spot lighter than the base (the first v3 pilot added a 2-row lit band,
  +0.07, nudged warmer, and Khoi rejected it as glossy).  Very light pixels come only from markings (tiger barb gold bands, omul's
  silver stripe, a silverside's stripe) or from a pale belly material.
- One row a step darker under the top outline is fine; a dark back band is not (unless the species is countershaded, below).
- The lower ~45 % darkens one step per row toward the belly (refs: the lowest rows -0.24 L, p10 -0.36); the first step is mixed
  in small clusters, not a ruler line.  Not near-black: the belly stays a coloured dark (Khoi: too-dark bellies were the worst
  problem of the old fs sprites).
- The tail end may sit a step darker.
- Colour regions differ in VALUE: an orange breast sits darker than an olive flank (pf ram), a white belly lighter than a brown
  back.  A region that changes only hue reads flat.
- Countershaded species (silver fish, catfish, salmonids): a darker back material, a pale belly material, a short belly shadow
  (ac omul, whitefish, Biwa catfish).

**D. Colour.**
- Each material is a short ramp in even steps (~7 CIE L, ~0.07 OKLab); shading moves along it.  24-67 body colours, the 8 most
  common covering 60-88 % (refs p10-p90).
- Shadows keep their chroma (about x0.96 per step) and lean slightly redder on warm hues, toward the water's teal / blue on cool
  ones; light tones get NO warm or chroma boost.
- Body median about water + 0.05 .. +0.2 L (refs p50 +0.14).  Colours are the species' own, fitted to the biome's water as bw does
  (bodies sit in or beside the water's family; signature colours - red fins, neon lines, an ear flap - stay flat and saturated).

**E. Pattern.**  Hand-placed, from the photos: spots, bars, stripes, scale rows, nets.  Marks follow the volume (a step darker or
lighter) or are flat signature colours.  No random noise, no chessboard scale texture, no 1 px salt and pepper.

**F. Outline.**  Every outline pixel is a darker shade of the body pixel inside it (same hue, within a few degrees): strong on the
lit top (~-0.15 .. -0.3 L), soft under the dark belly; never one black line around a multi-coloured animal.  Pale slim bodies need
a firmer belly edge (tidewater silverside).

**G. Eye and mouth** (`pixel_art_guidelines.md` 2).  One eye: a light pixel directly over a near-black pupil; an iris ring at the
lower left, an iris colour pixel above for red-topped eyes.  A normal fish's snout tip is <= 3 px tall (`narrow_mouth`); no mouth
line.
**No mouths (Khoi 26 Nov 2026, every creature in the game):** no mouth line, no teeth, no projecting lower jaw, no sucker lips,
no jaw line along a gar beak.  The snout shape (`narrow_mouth()` caps the tip at <= 3 px) is enough; the mouth reads from the
silhouette.  Removed from cs (pike cichlid, golden dorado, snook), fs (3 suckers, muskellunge), ms (amur sleeper, pike, mandarin
fish), bb (sleepy cod), by (largemouth bass, flathead catfish, three gars, alligator) and uc; markings ON the snout (a red lip
patch, an eye stripe) stay.
**Exception (Khoi 26 Nov 2026):** the cold seep fish known by their jaws - black swallower, stoplight loosejaw, fangtooth,
viperfish, pelican eel, and the humpback anglerfish (added 26 Nov) - keep an open mouth with teeth, hand-placed as a small pixel grid at the snout (`remake_v3_sp1.head_tpl`):
the jaws in a lighter body tone so they read on dark water, a mouth-dark inside, 1 px white teeth.  A cut-in wedge reads as noise.

**H. Fins** - decided fin by fin from the photos: spiny vs soft, spines as darker rays, soft rays as 1 px lines (regular, broken or
none), rims (dark, light, coloured), colour per fin (not one biome tint), signature colours on the rim or tip.  Lighter than the
water (refs: fin median +0.19 L over the water), alpha 150-230 in a few steps, denser at the base, clearly attached.
Every fin the species has must SHOW (Khoi, 25 Nov 2026, after a muskellunge without pectorals): a fin that draws 0 px (a blade
placed on the sloping throat and swept back into the deeper flank) or 1-2 px counts as missing.  Pelvics: at least 3-4 px outside
the body.  Pectorals: on fish with a frame >= 40 px (the refs leave them off ~32 px fish) - hanging under the belly behind the gill
on slim fish, a wedge lying over the lower flank (lighter or darker than the body, darker leading edge) on deep fish.  Fish without
a fin in life stay without it (lampreys: no paired fins; knifefish: no pelvics, dorsal or tail).  `paired.py` applies this to
every v3 fish: `return cr.render(paired(cr, fins, f, ...))`.  Direction (Khoi, 26 Nov 2026): creatures face RIGHT, so every paired
fin, paddle or limb drawn by hand sweeps BACK toward the tail (its tip LEFT of its root); mirror a pixel map written the other way
(the first lungfish paddles pointed forward).

**I. Barbels and filaments** - 1 px lines, pale or the species' colour, alpha ~190-210, swaying one pixel with the gait (ac Biwa
catfish); a filament sits on a fin membrane.  Keep them inside the frame with a pixel to spare.

**J. Motion** - A-B-A-C at 0.12 s; the body is static; the tail swings as one piece 1-2 px; dorsal / anal / pelvic flutter about a
pixel at the free edge; pectorals scull; barbels sway; per-species gait (`creature_workflow.md` gait table).  Eels keep this rule too: the body stays static on its resting curve (as the fs
lamprey) and the motion goes into the long dorsal / anal fin fold, whose height ripples A-B-A-C (`ripple()` in remake_v3_ms5.py),
plus the tail swing.  Rejected (Khoi, 25 Nov 2026): any body wave at 5-7 px depth - re-drawn per frame (texture flickers), pixel
columns shifted by a standing wave or a rear bend (the body breaks into loose steps).  Rays (Khoi, 26 Nov 2026): the disc stays exactly as drawn; only the BELLY undulates - 0-2 px rows of the
pale underside added under the disc along a sine wave that shifts a quarter wavelength in B and C (the drawing sits 2 rows above
the floor so the wave crests touch it; `freshwater_whipray` in remake_v3_bb6.py).  Rejected: shifting the disc's pixel columns
(reads as the body cut into pieces and lifted in turn).

**K. Sheets** - swimmers 1 row (`move`), crawlers 2 rows (`move`, `idle`, lowest pixel on the last row), crabs 3 (`move`, `idle`,
`wave`); 4 frames each; `<prefix>_<name>_<swim|move>_<W>x<H>_4f.png` with its `.aseprite`.

**L. Roster** (new biomes) - aquarium, commercial or aesthetic value, true to the habitat and unlike every other species in the
project; no mammals, birds, SNAKES (Khoi, 26 Nov 2026: none anywhere in the game; the bb file snake became the sleepy cod, the by
rainbow snake is still to replace), worms, insects, too-small crustaceans, non-moving animals, or animals that cannot live fully
underwater;
jellyfish wait for their own class.

## 2. How a creature is checked
1. **Automatic** - `python .agents/tools/handdraw/stylecheck.py <sheets> [--refs a,b] [--counter name,..] [--budget]`.
   HARD lines must be fixed (layout, A-B-A-C, nothing moving, frame > 72 px).  FLAG lines are questions to answer on the board:
   value range, palette size, back / belly values, eye stacks, snout height, outline strength, fin lightness and alpha, inner body
   pixels changing between frames.  Calibrated on the 91 ref swimmers (0 HARD apart from pf pea puffer's old cycle); the refs trip
   flags too, so a flag is never a verdict.  `--ref-table` prints the reference ranges below.
2. **Board** - old | new | the render refs on the biome water at 5x, the value map (OKLab L as grey, fins tinted), the 4 frames with
   the moving-pixel map, a GIF; the new sprite on its own background (`Claude outputs/pipeline_study/batches/batch_board.py`).
3. **Three independent checks** (Khoi, 25 Nov 2026), before the finish: **silhouette** - the species is recognisable from the
   filled black shape alone (the board's silhouette row); **anatomy** - head, neck, shell / body, fins, legs built the way the
   animal is (non-fish: separate parts composited, e.g. turtle head under the shell, a neck notch); **pixel clusters** - marks and
   limbs are clear clusters, no crumbs, no 1-2 px stick legs.  Keep the canvas and the facing the same for all, but never force
   one head / body / limb ratio on every species: the silhouette differences are what let a player tell them apart.
4. **Visual checklist** (not measurable): no highlight streak or glossy band on the value map; the body reads as one rounded mass;
   regions differ in value; the species is recognisable from its photos at 1x; fins attached and lighter than the water; nothing
   flickers; it does not look like another species in the project.
5. **Khoi's ok** per batch of 5-7 species; fix only what he names and show it again.  Install after every batch of the biome is
   approved.

## 3. Reference ranges (pf / bw / ac swimmers, frame 0, OKLab; `stylecheck.py --ref-table`, 25 Nov 2026)
| Metric | p10 | p50 | p90 | Meaning |
| --- | --- | --- | --- | --- |
| L range (p95 - p5 inside the body) | 0.37 | 0.50 | 0.66 | contrast inside the body |
| body colours | 24 | 34 | 67 | palette size |
| 8 most common colours cover | 0.60 | 0.78 | 0.88 | palette concentration |
| back row vs column median | -0.13 | 0.00 | 0.00 | back not darker than the flank |
| belly row vs column median | -0.36 | -0.24 | 0.00 | belly darkening |
| outline vs the body inside it | -0.27 | -0.16 | -0.08 | outline strength |
| body median vs water | -0.03 | +0.14 | +0.23 | body against the water |
| fin median vs water | +0.02 | +0.19 | +0.34 | fins against the water |
| body length / depth | 1.44 | 2.27 | 3.83 | silhouettes vary widely |
| body length (px) | 22 | 26 | 39 | size |
The approved v3 cs sprites sit at L range 0.24-0.50 (flagged low on several), 22-44 colours, back 0 .. -0.12, belly -0.18 .. +0.04
on slim fish, outline -0.11 .. -0.42.

## 4. Rejected looks (do not repeat)
- A thin lit band or light patch on the body ("căng bóng", 25 Nov 2026).
- One value over the whole body, regions that change only hue, a dark back row and a heavy outline: a flat cut-out (v2 cs / ms).
- Chessboard or random noise textures; many-colour gradients that fake light (v1).
- Bodies too big / too round; frames that crowd the tank.
- Square snouts, mouth lines, second eyes; spindly bare filaments; fins as grey ghosts at the water's lightness.
- Background repainting to rescue creatures (cs, fs gradient overlays): fix the creature instead.
- Long cylindrical predators (pikes, snakehead, gar, pintado) that taper evenly from the deepest point to the head or tail: a
  "pencil tip" (25 Nov 2026). Keep the depth nearly full to the head and only narrow at the snout and a thick peduncle
  (`body()` with a_tail / a_head about 2.0-2.4, ped about 0.5; see `pike_body` in remake_v3_ms4.py).
- Salamanders / newts (Khoi, 25 Nov 2026): a thin body over stout splayed legs, legs slanting 4-5 px out from the hip, a mouth
  line.  Draw them as hand-placed layer grids (Claude outputs/salamander_aseprite/build_salamanders.lua, .agents/tools/handdraw/
  amphib_ms.py): near legs only, nearly upright (about 2 px slant, 4-5 px wide), feet on the floor row with an open belly arch,
  the body deep enough that the legs look slim, no mouth line, eyes and spots never stretched when the body is deepened.
- Crawling turtles (Khoi, 25-26 Nov 2026): a shell set high on long splayed legs, and a big round head on a thin low neck (a
  ball on a stick).  The shell sits low so only shank and foot show (2-3 rows, slim, near-upright); the head is small for the
  shell (about 5 rows) on a neck as deep as its lower part that comes straight out from under the front of the shell
  (`crawl_turtle` in remake_v3_cs8.py).
