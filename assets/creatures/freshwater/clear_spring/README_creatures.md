# Clear Spring - creature style (prefix `cs_`)

**Current style: remake v3 (25 Nov 2026, all 40 species).** Every sheet was redrawn to the creature style standard
(`.agents/rules/creature_style_standard.md`) in seven batches, each approved by Khoi: body shape, pattern, fins, barbels and legs
from photos of each species; volume rendering (`volume.py`: the base tone is the lightest broad region, the belly darkens one step
per row, colour regions differ in value, no highlight streak); colours fitted to the spring water; moderate sizes (18 frames
shrank - see the roster). Code: `.agents/tools/handdraw/remake_v3_cs1.py` .. `remake_v3_cs8.py`; the design card above each
species function is the authority for that species. Silhouettes `body()` cannot make are traced from photos with
`shapes.outline()` (pacu, cascarudo, cascudo, fat sleeper, flounder, crayfish, crab, turtle shells); the turtles' heads, necks
and limbs are hand-placed pixel clusters. Checked with `checks.py` and `stylecheck.py` (0 HARD), every `.aseprite` rebuilt with
0 pixel mismatches. Everything below the roster's "Remake v3" notes is the history of earlier passes (hand-drawn v1 / v2,
generator styles v1-v5, the redesign pass).

Biome look: crystal-clear aquamarine spring water, strong sun from above, white sand and limestone. The roster mixes the
Florida spring runs (shiners, killifish, sunfish, gar, sturgeon, snook, mullet) and the clear springs of Bonito / Pantanal in
Brazil (characins, cichlids, catfish, pacu, dorado, crab). Every animal is fully aquatic.

All 40 creatures were redrawn from scratch in October 2026 following the BW workflow
(`assets/creatures/freshwater/blackwater/README_creatures.md`), using only the species names as input: no earlier cs sprite,
size, texture or colour was used. Each species was first defined by its real anatomy and markings (step 1), then drawn at 1:1.

Style v2 (October 2026): after a study of the ac / bw / pf creatures (motion, colour and fin texture), the whole roster was
re-rendered with softer translucent fins, a lighter outline and warmer highlights, and every swimmer got its own swimming gait
(how its fins move and how fast it beats; see "Swimming gait" below). Anatomy, markings and colours per species are unchanged;
several frame sizes changed with the new fin motion (cambeva, cascudo and southern flounder became flatter). Part-built animals
(crayfish, crab, turtles, snail) only take the warmer highlights. (Correction: the warmer highlight listed for v2 was never
actually applied by the generator; the v2 sheets used #fff6dc. v3 replaces both.)

Style v3 (October 2026): smoothness and fit to the water. A comparison with bw / ac showed three gaps. (1) Bodies read as stacked
horizontal stripes (three colour bands, each with its own tone ramp, plus 1 px highlight lines and thin markings; 2.5 light/dark
reversals per column vs 2.0 in bw, about 50 colours per sprite vs 28) and silhouettes had uneven stair runs (9% of contour steps
vs 0% in bw). (2) Several species packed fine repeats (1 px checkers, many thin stripes, barcode bars). (3) The water is far
lighter than in bw / ac (L 0.73 vs 0.46-0.49) and a single cyan hue, while most fish sat in yellow-olive - neither the water's
colour family nor its complement - so they looked pasted on. v3 renders each body as one volume with clean silhouettes, colours
every species from fixed colour families derived from the background, and redesigns every species as one memorable set (body
shape + fin set + barbels / filaments + pattern + colour). Motion (the swimming gaits) is unchanged.

Style v4 (October 2026, the 30 swimmers): shading and fins measured against the ac / bw / pf sprites species by species (110
features per sprite, compared as distributions and against the reference fish of the same shape, not as averages). v3 bodies
were too flat or too glossy: the light tones jumped 0.23 in lightness from tone 3 to tone 4 (bw: about 0.10 per step), so the
brightest pixels stood out as a patch, the light sat mid-body (bw: upper third) and the back under the dorsal fin was darker than
the body. Fins drew their rays as alpha stripes, used 6-7 colours (refs 10-13), sat 0.17-0.32 lighter than the body (refs
0.03-0.14) and moved mostly at the tips. v4 keeps every species' anatomy, set, colours and frame size and changes how they are
rendered (generator `v4/build_v4.py cs`, settings per species in `v4/params/cs.json`; process in
`.agents/rules/creature_workflow.md`, stage 2). Pacu is kept matte on purpose.

Reference method (31 October 2026, all 40 species): a study of all 90 ac / bw / pf swimmers showed that their light is a band
across the upper-middle flank, the back row sits about 0.1 under the body median, bellies stay at or above the body median, head
and tail ends are a step darker and body medians stay near L 0.55 whatever the water. A second look found what still made cs read
"thô, gai góc": flat bodies (top-to-bottom spread 0.078 vs refs 0.107, ends not darker), dull fins no lighter than the body with
one-pixel spikes on their edges, and ruler-straight marks. Each swimmer and bottom fish was then fitted to its 3 nearest-shape
reference fish (`v4/fit_light.py`; the 5 bottom fish against the refs' crawling fish; settings in `v4/params/cs.json`): profile at
the refs' own contrast, whole-body spread, darker ends, belly not darker than the body, fins as light as the refs' fins with clean
edges, large marks slightly irregular (small spots, scute rows, thin lines and rings exact), near-black marks as dark shades of
their hue. Golden dorado keeps its first-fit light (the refit made the gold muddy). The 5 part-built crawlers (crayfish, crab, two
turtles, snail) keep their drawing; their outlines and near-black marks became dark shades (`PILOT_PARTFLOOR`). Colours, sets and
scenes are unchanged; cascudo's frame is 48x20 (was 48x22).

Non-fish animals (31 October 2026): the crab, cave crayfish, two musk / toad-headed turtles and the elimia were redrawn from photos of each species in `crawl2.py` (wired into the biome
module; settings `stage: parts2` in `v4/params/cs.json`): one rounded body mass lit from the upper front, natural colour, soft
grooves instead of light / dark segment stripes, pale soft parts and thin translucent legs / antennae / tentacles, guideline eyes
with an iris ring. Their frame sizes changed (scenes rewritten; the old sheets were moved to `_gen/_to_delete`).

## Redesign Pass (November 2026, all 40 species)
A systematic redesign of all 40 Clear Spring creatures to eliminate the "samey" silhouette problem and replace muddy, gritty textures with crisp cel-shading:
1. **Silhouette Differentiation**: Replaced generic shared body archetypes (DEEP, MINNOW, TETRA) with hand-crafted, anatomically distinct profiles (`P`) for each species. Distinctive head slopes, fin insertions, peduncle proportions, and tail shapes (e.g. hooked predator jaw for snook, fleshy suction snout for curimbata, deep diamond disc for pacu, elongated shovel-head for pintado and sturgeon).
2. **Clean Cel-Shading over Dithering**: Micro-dithering noise is disabled (`PILOT_DITH = 0.0`), eliminating salt-and-pepper grain and producing solid, readable light bands (4-15px clusters) matching BW and PF reference quality.
3. **Vibrant & Cohesive Coloration**: Removed artificial "bracket the water" constraints that had suppressed body lightness ($L < 0.52$) and banned warm golds/ambers. Natural body lightness restored to $L \approx 0.55 - 0.80$, featuring sunlit golden catchlights (`#fff4d4` / silvery reflections) and luminous accents (golden dorado vibrant gold, amber/coral fin rays, turquoise cheeks and chins), with shadows tinted to deep spring aquamarine (`#103436`).
4. **Selective Outlining (Sel-out)**: Outline luminance lifted from pitch-black (`0.16`) to readable soft tones ($0.28 - 0.38$) with lit top contours, preventing the sticker look while ensuring clear depth separation against sand and water.

## Water and colour families (v3)
For the 30 swimmers the v4 pass ("Shading and fins" below) replaces the lit tones 4-5, the highlight colour and the fin
rendering described here; the families, hue rule, chroma and tones 0-3 still apply. Crawlers keep v3 as written.

- The background (far + mid + near) is one cyan-teal hue (OKLab hue -176) at low chroma (0.055-0.09) and very light where the fish
  swim: L 0.81 at the surface, 0.71 at mid depth, 0.54-0.60 just above the floor; the floor and rocks are dark grey-green. There is
  no warm colour in the scene.
- Every creature brackets the water: its lit parts sit above the water lightness (+0.13 on average), its body tones below it
  (-0.21) and its outline well below (-0.35). No body tone sits inside the band the fish swim in (L 0.70-0.82).
- Hue rule: bodies are either analogous to the water (within 45 deg: teal, aqua, sea green, azure) or neutral (silver, pearl,
  charcoal); warm complements (over 110 deg: sand, bronze, amber, coral, red) are muted on bodies and saturated only as accents
  (fins, spots, eyes, breasts). Yellow-olive, lime and violet (45-110 deg from the water) are not used on bodies; yellow tails
  became amber. Body chroma stays at about half the water's (0.53), like bw (0.61) and ac (0.33).
- Colour families (6 tones dark to light at L 0.28 0.40 0.52 0.63 | 0.86 0.95; generator `pal.FAM`):

| Family | Tones | Use |
|---|---|---|
| A1 aqua silver | #112e2e #314e4d #556f6e #788e8e #c3d5d5 #e6f1f1 | silver tetras, shiners, mullet, silverside, piau, curimbata |
| A2 slate teal | #052f35 #284e55 #4e7076 #718f95 #bfd6da #e4f1f4 | dark backs, pacu, spotted sunfish, pintado |
| A3 sea green | #0a3123 #285140 #4a7361 #6d9382 #bdd9cb #e3f3eb | moenkhausia, flagfish, pearl cichlid, chubsucker, piracanjuba, gar |
| A4 azure steel | #0f2c3c #2b4c5f #4f6d7f #728e9e #bfd5e2 #e5f0f7 | seminole killifish, sailfin molly |
| N1 pearl / charcoal | #2c2822 #4b4741 #6d6861 #8d8881 #d4d0ca #f1eee9 | pike cichlid, sturgeon back, cascarudo, fat sleeper, bellies |
| C1 sand bronze | #372513 #5b422a #7f6347 #a18366 #e4ccb6 #f8ece1 | coastal shiner, pyrrhulina, darter, chanchito, bass, knifefish, snook back, bottom fish |
| C2 amber gold | #3d2200 #683c00 #925b00 #b97a13 #fac787 #ffeacb | golden dorado; amber fins and tails |
| C3 coral tangerine | #4a1500 #792c00 #a84811 #d16631 #ffbc9a #ffe5d3 | redbreast and pacu breasts, ironcolor blush, orange fins |
| C4 signal red | #4f0b08 #831b16 #b6322b #dd574b #ffb5a9 #ffe3dc | red fins and eyes |

- Shadows and the outline tint lean to deep teal (#123a44 / #0c2228); highlights are cool water-white (#eef8f2), not cream.
  Colours not taken from a family (the part-built animals, a few accents) are fitted the same way by the generator: kept out of
  the water band and steered out of the yellow-olive band.
- Signature accents keep their own colour: Buenos Aires tetra / piraputanga / piracanjuba red fins, yellowtail lambari amber tail,
  flagfish red lines, redbreast and pacu orange breasts, Suwannee bass turquoise chin, golden dorado gold, piau and snook amber fins,
  fat sleeper blue shoulder spot, crab claws.
- Translucent fins keep the body's own hue with only a light aqua tint (#a6dcd4, about 15%); alpha falls from about 185 at the base
  to about 110 at the edge in fine steps of 12, and the clear membrane lightens slightly toward the free edge. Fin rays are sparse
  (about every third pixel), only about 0.09 darker than the membrane and fade out toward the edge. Clear fins get a faint light
  rim; coloured signature fins a slightly deeper rim of their own hue and a little more opacity. Fin markings run through the margin.

## Rendering (v3: smooth, as in bw)
Swimmers: texture, bottom outline, fin junctions and eyes as changed by v4 (next section); crawlers as written.

- One volume per body: in every column the value only falls away from the brightest pixel (upward to the back, downward to the
  belly) - no light/dark/light stripes. Deep bodies get a one-step darker inner rim (the bw severum look). Signature patches
  (breasts, chin) stay at mid depth: never washed out, never muddy.
- Tone zones are cleaned: no 1-2 px islands or notches between tones. Near-duplicate colours are merged (OKLab distance under
  0.016), about 30 opaque colours per sprite (bw: 28).
- Silhouettes follow pixel-art curves: on each side of the crest the stair runs are ordered so the slope changes steadily
  (1-2-3-5-8, not 4-2-2-5-3); stair corners are no longer cut.
- Outline: each edge pixel is a darker shade of the colour just inside it, tinted toward #0c2228; lit top edge (about 20% darker),
  sides about 38%, belly edge about 58% with the row above it pulled down.
- Markings: at most two or three motifs per species, nothing finer than 2 px except one defining line, repeats spaced at least their
  own width; no 1 px checkers. Lines that run along the body are drawn straight; spots are scattered naturally, not on a grid.
- Heads are clean: no mouth line and no dark gill line. Eyes: highlight pixel above a dark pupil, iris colour on the back side,
  a dark socket pixel under the pupil; large fish use a one-step wider eye.
- Every species is one memorable set - body shape + fin set + barbels / filaments + pattern + colour - listed in the species notes.
- Pelvic fins hang below the belly behind the pectorals.

## Shading and fins (v4, swimmers)
- Light tones climb in even steps of about 0.11 (bw 0.11, pf 0.085); the brightest tenth of the body is one small step above its
  neighbours (median 0.13, bw deep-bodied fish 0.13). The light sits in the upper third (0.35 from the back edge; bw 0.33, pf
  0.35) and the band under the back stays about +0.06 above the body's median instead of darkening. No highlight spot, no
  near-white: the lightest tone a body may use is set per species (pacu stops one step lower: matte).
- Neighbouring tones mix in small clusters where the form turns (2 px cells, anchored to the body so frames do not flicker); no
  single pixel sits alone in another colour. The largest flat one-colour area is about 18% of the body (refs at most 26%).
- Colour: lights drift a few degrees toward yellow and darks away from it (bw +8 / +7, ours +4 / +5); dark tones are desaturated
  like the refs; outline hues stay out of the water's discord band; the bottom outline follows the body's lightness instead of a
  fixed floor; the outline continues where the body meets a translucent fin. Pupil #060d0c with a cool catchlight #e3eeec.
- Fins: alpha falls smoothly from the base (about 180) to the free edge (about 155, edge pixels a little thinner) with no ray
  alpha; the membrane lightens from base to edge in four bands with a soft mottle, rays are only a faint colour line; fins carry
  10-15 colours and sit close to the body's tone (median +0.02 to +0.05).
- Fin motion keeps each species' gait and gives each fin kind its own movement: the tail swings up and down as one piece (most of
  its pixels change every frame, as in the refs); dorsal and anal fins move at the trailing tips (tips / ripple / whole per gait)
  and trace a loop - back in frame B, lifting away from the body in D - instead of mirroring the tail; the anal fin follows the
  tail's vertical direction; pectorals scull or flap per gait. Frames A and C stay identical.

## Sheets
- Remake v3 (current): swimmers 1 row (`move`), crawlers 2 rows (`move`, `idle`), the crab 3 rows (`move`, `idle`, `wave`); 4 frames
  each, A-B-A-C for swimmers; the body stays still, only fins, tail, barbels, legs and antennae move; crawlers touch the last row.
  Files `cs_<name>_<swim|move>_<W>x<H>_4f.png` with `cs_<name>.aseprite` (one frame per cell, 0.12 s, one tag per row).
- History (generator styles): swimmers had 6 direction rows and crawlers 4 rows; those sheets are gone.

## Swimming gait
Real fish do not all swim the same way, and neither do the ac / bw / pf references: a neon only flicks its tail tip, a cichlid
ripples its soft dorsal and anal fins and sculls with its pectorals, an arowana sways its rear fins with the tail as one unit, a
knifefish moves only its ribbon fin, and big slow fish beat at 5-6 fps while small darting ones beat at 10. Each cs swimmer
therefore has a gait (a table in the sprite generator) that sets which fins move, how, and the scene's `animation_fps`:

| Gait | Motion | fps | Species |
|---|---|---|---|
| dart | quick tail beat, the other fins hold still | 10-11 | coastal shiner, ironcolor shiner, tidewater silverside (11) |
| tetra | tail plus the whole dorsal and anal fins sway | 10 | buenos aires tetra, moenkhausia bonita |
| cruise | tail-led, dorsal and anal flutter only at the rear tips | 7-10 | yellowtail lambari (10), lake chubsucker (7), three spot piau, striped mullet (9), curimbata, common snook (7) |
| power | wide tail beat, other fins quiet | 8-9 | golden dorado (8), piraputanga, piracanjuba |
| killi | rear-set dorsal and anal swing with the tail (flagfish: its long dorsal ripples) | 8 | seminole killifish, florida flagfish |
| hover | sculls with the pectorals, small tail beat, dorsal ripples | 8 | spotted pyrrhulina |
| sail | the sail dorsal ripples along its whole length | 8 | sailfin molly |
| darter | big pectoral fans flap, short tail beat | 8 | swamp darter |
| cichlid | soft dorsal and anal margins ripple, pectorals scull | 7 | pearl cichlid, chanchito |
| sunfish | as cichlid with stronger pectoral sculling | 7 | redbreast sunfish, spotted sunfish, suwannee bass (wider tail, less pectoral) |
| stalker | long dorsal ripples, tail barely moves | 7 | pike cichlid |
| gar | dorsal and anal (set far back) move with the tail as one unit, pectorals scull | 5 | florida gar |
| deep | deep body, steady tail, pectorals scull | 6 | pacu |
| catfish | long anal fin ripples, barbels sway | 6 | pintado |
| sturgeon | heavy slow tail beat, barbels | 5 | gulf sturgeon |
| ribbon | only the anal ribbon fin waves | 8 | banded knifefish |

Since v4 the tail swings as one piece in every gait (as in the refs); the gait still decides which other fins move, how, and
the beat.

## Roster (40 species: 30 swimmers, 10 crawlers)
| Group | Species (frame) |
|---|---|
| Small swimmers | buenos aires tetra 36x26, coastal shiner 36x22, ironcolor shiner 34x22, moenkhausia bonita 36x26, yellowtail lambari 38x28, spotted pyrrhulina 38x26, seminole killifish 40x26, swamp darter 32x20, tidewater silverside 36x20, florida flagfish 36x28, sailfin molly 40x32 |
| Medium swimmers | pearl cichlid 40x28, chanchito 42x32, pike cichlid 48x22, lake chubsucker 44x30, redbreast sunfish 40x30, spotted sunfish 40x30, suwannee bass 48x28, three spot piau 46x22, striped mullet 46x22, banded knifefish 50x20 |
| Large swimmers | curimbata 52x30, piraputanga 50x26, piracanjuba 54x28, golden dorado 58x26, common snook 56x26, florida gar 58x22, pacu 48x38, pintado 64x22, gulf sturgeon 64x22 |
| Bottom dwellers and crawlers | cambeva 42x12, cascarudo 46x16, cascudo 48x22, fat sleeper 42x22, southern flounder 42x22, florida cave crayfish 52x18, pantanal crab 38x20, loggerhead musk turtle 36x16, toad headed turtle 42x14, rasp elimia 30x16 |

## Species notes and scene tuning
| Species | Sheet | Band / speed | Defining set (remake v3, 25 Nov 2026: shape / fins / barbels / pattern / colour) |
|---|---|---|---|
| buenos aires tetra | swim 36x26 | y 40-200, speed 26 | classic tetra / silver flank, olive-grey back, faint blue-silver line / black WEDGE on the peduncle running on as a streak through the tail / RED tail lobes, anal, pelvics, adipose; dorsal red at the base, pale tip / red-topped eye |
| coastal shiner | swim 36x22 | y 20-170, speed 30 | slim minnow / olive back with dark-edged scales / broad dusky steel-blue LATERAL BAND from the snout to the tail base / silver below / clear fins, forked tail |
| ironcolor shiner | swim 34x22 | y 40-200, speed 28 | slim golden-amber minnow / BLACK BAND from the lips through the eye to the tail base with a pale gold stripe on top / tangerine blush on the lower fins |
| moenkhausia bonita | swim 36x26 | y 30-200, speed 26 | small olive-gold tetra with a fine scale net / RED-topped eye / black WEDGE on the peduncle / yellow tail with BLACK TIPS / yellow dorsal and anal with orange tips |
| yellowtail lambari | swim 38x28 | y 20-180, speed 30 | deep silver characin with big mirror-scale rows / dark HUMERAL oval / black caudal spot running as a streak through the tail / bright YELLOW tail, anal, pelvics, adipose |
| spotted pyrrhulina | swim 38x26 | y 8-120, speed 20 | slim salmon-tan surface fish / dark STRIPE snout - eye - gill / two loose rows of rust dots / dorsal with a BLACK SPOT and a pale tip / upper tail lobe longer / tangerine anal and pelvics |
| seminole killifish | swim 40x26 | y 4-110, speed 24 | big flat-headed killifish with an upturned mouth / olive-gold back with dark-edged scales / rows of fine dark DOTS, dense on the rear half / blue-green gill sheen / dorsal and anal set far back / square tail with a dusky edge |
| swamp darter | swim 32x20 | y 196-256, speed 12 | tiny slender darter / straw-olive, speckled back / row of 8 small dark BLOTCHES / snout bar and TEARDROP under the eye / three dots at the tail base / banded tail / spiny + soft dorsals / fan pectoral over the flank |
| tidewater silverside | swim 36x20 | y 0-80, speed 32 | slender glassy pencil / straw-green with a scale net on the back / SILVER STRIPE with a dark upper edge / two small dorsals, long sickle anal, deeply forked tail |
| florida flagfish | swim 36x28 | y 120-240, speed 16 | deep square killifish (male) / olive with darker mottling / alternating rows of RED dots and pearly turquoise spangles (the flag) / dark BLOTCH mid-side / red-dotted fins |
| sailfin molly | swim 40x32 | y 0-120, speed 18 | wild male / pale gold-silver with rows of scale dots / orange throat / HUGE grey-blue SAIL dorsal with dark spots and an amber rim / round cobalt-blue tail with dark dots |
| pearl cichlid | swim 40x28 | y 90-230, speed 15 | Geophagus brasiliensis: deep oval, long sloping forehead, eye high / golden olive with a pearly blue SPANGLE on every scale / black BLOTCH mid-side / bar through the eye / spiny dorsal with red-orange tips / golden-orange soft fins with spangles |
| chanchito | swim 42x32 | y 110-240, speed 16 | compact olive-yellow cichlid / six dark VERTICAL BARS with blue-green scale dots between / black BLOTCH on the 4th bar / RED eye / rounded YELLOW tail / dark pelvics |
| pike cichlid | swim 48x22 | y 150-250, speed 22 | long pike-shaped predator with a projecting lower jaw / pearl dots on grey / stripe from the snout through the eye to a gold-ringed OCELLUS / midline dashes / yellow chest / dusky spotted fins |
| lake chubsucker | swim 44x30 | y 150-250, speed 16 | stout oval sucker (adult) / golden bronze with a dark-edged SCALE NET / high rounded dorsal / moderately forked tail / amber fins, orange lower fins / gold-orange eye |
| redbreast sunfish | swim 40x30 | y 60-220, speed 18 | deep round sunfish / olive flank with rust spots / coral-orange BREAST darker than the flank / long black EAR FLAP / turquoise cheek streaks / spiny + soft dorsal |
| spotted sunfish | swim 40x30 | y 80-230, speed 16 | deep round sunfish / olive-bronze with a black SPECK on every scale / rust-orange breast of spring males / RED eye / short black ear flap with a pale rim / dusky fins |
| suwannee bass | swim 48x28 | y 100-240, speed 20 | chunky small bass / golden olive-brown with mottled saddles / midline DIAMOND BLOTCHES joined into a jagged band / cheek lines / RED eye / turquoise chin (males) |
| three spot piau | swim 46x22 | y 120-250, speed 22 | fusiform headstander / tan-silver with faint scale rows / THREE round BLACK SPOTS on the midline / yellow anal, pelvics and pectorals / small adipose |
| striped mullet | swim 46x22 | y 10-150, speed 26 | torpedo with a broad BLUNT head / blue-grey back, silver flank with thin dark lengthwise STRIPES / blue spot at the pectoral base / two small dorsals far apart / forked tail with a dark edge |
| banded knifefish | swim 50x20 | y 190-256, speed 12 | eel-like knifefish, no dorsal / no tail fin / tan with OBLIQUE dark bands / one long rippling ANAL ribbon / pointed tail |
| curimbata | swim 52x30 | y 130-250, speed 18 | high-backed detritivore / bright silver with lines along the scale rows / tall dorsal with dark spots / forked tail and anal with dark BANDS / pinkish pelvics / adipose |
| piraputanga | swim 50x26 | y 10-160, speed 30 | sleek Brycon / slate back, silver-blue upper flank, GOLDEN lower flank / dark midline stripe running on as a BLACK STREAK through a RED-ORANGE tail / red-orange anal edge, orange-tipped dorsal, red adipose |
| piracanjuba | swim 54x28 | y 40-200, speed 28 | deep, humped Brycon / bronze-silver with dotted scale LINES / RED tail with a dark central streak / red anal and pelvics / grey dorsal |
| golden dorado | swim 58x26 | y 30-200, speed 32 | powerful GOLD predator with a projecting lower jaw / rows of dark dots / gold-orange fins / tail crossed by a BLACK BAND |
| common snook | swim 56x26 | y 80-230, speed 24 | long predator with a concave forehead and a jutting lower jaw / silver, olive-grey back / jet-black LATERAL LINE to the tail fork / two dorsals / yellow anal and pelvics |
| florida gar | swim 58x22 | y 10-140, speed 14 | long round tube with a SHORT BROAD BEAK / olive-brown back, pale belly / round dark SPOTS all over body and fins / dorsal and anal set far back / rounded tail |
| pacu | swim 48x38 | y 60-220, speed 18 | deep round DISC traced from photos (blunt head, small mouth) / matte silver-grey with fine speckles, slate back / orange wash on the chest / dark grey tall pointed dorsal and long anal led by a dark ray / forked tail |
| pintado | swim 64x22 | y 190-256, speed 16 | long SHOVEL-NOSED catfish / olive-grey back with round black spots above a wavy border / cream belly / one long maxillary and two chin barbels / falcate dorsal, adipose, spotted forked tail |
| gulf sturgeon | swim 64x22 | y 200-256, speed 14 | shark-like sturgeon / long pointed snout / pale SCUTE rows along the back and mid-flank / olive-brown back, cream belly / two barbels under the snout / heterocercal tail |
| cambeva | crawl 42x12 | floor, speed 10 | long PENCIL catfish / tan with rows of dark blotches / three pairs of short whisker barbels / tiny eyes on top / dorsal and anal set far back |
| cascarudo | crawl 46x16 | floor, speed 8 | ARMOURED catfish traced from photos / olive grey-brown with slanted PLATE joins on a midline seam / two pairs of barbels / spined dorsal and adipose / big rounded dark tail |
| cascudo | crawl 48x22 | floor, speed 6 | PLECO traced from photos: head rising to the dorsal origin, flat belly / grey-tan with round dark SPOTS / tall spotted SAIL dorsal / lower tail lobe longer / pectorals and pelvics on the floor |
| fat sleeper | crawl 42x22 | floor, speed 8 | robust rounded sleeper resting on the floor / dark olive-brown with mottled bars and pale flecks / BLUE SHOULDER SPOT / gold eye / red-dotted dorsals, anal and tail |
| southern flounder | crawl 42x22 | floor, speed 6 | flat oval FLATFISH (traced) lying on the sand / olive-brown with diffuse blotches (no ocelli) / both eyes close together on the head / rippling fringe dorsal |
| florida cave crayfish | crawl 52x18 | floor, speed 10 | ghost-white, faint pink cave crayfish / smooth carapace with a cervical groove, segmented abdomen, tail fan / pale eye nubs / two long antennae / slender chelae / four thin legs |
| pantanal crab | crawl 38x20 | floor, speed 10 | Dilocarcinus pagei, front-on: RED carapace lit on top, darker to the rim, H groove / eyes on stalks / orange-red claws with dark tips / jointed darker legs |
| loggerhead musk turtle | crawl 36x16 | floor, speed 6 | high asymmetric DOME, brown-orange with dark streaks / big broad head on a short neck, two flesh barbels / jointed legs: front elbow back + foot forward, hind knee forward + foot back |
| toad headed turtle | crawl 42x14 | floor, speed 6 | low flat olive-brown shell with curved seams / broad flat head with a stepped top, eyes on top / yellow lower jaw as one wedge / jointed legs with splayed toes |
| rasp elimia | crawl 30x16 | floor, speed 2 | tall turreted olive-brown shell with axial ribs, lit top-left / dark aperture / tear-drop operculum / pale grey foot with a darker sole / slender tentacles |

## Scenes
`scenes/creatures/freshwater/clear_spring/cs_<name>.tscn` inherit `swimmer_base.tscn` or `crawler_base.tscn` and set the sheet,
`frame_size`, `animation_fps`, `speed`, the swim `area` band (surface 0, floor about 264), `crowd_radius` and, for slow species,
`rest_time` / `move_time` / `idle_time`. The showcase is `scenes/aquarium/cs_aquarium.tscn`.

## Patch 29 Nov 2026
- Fin audit / patch sheets replaced (fincheck.py, data/fin_patches.json, install_patch_2911.py): buenos_aires_tetra, cascarudo, cascudo, curimbata, moenkhausia_bonita, piracanjuba, piraputanga, three_spot_piau, tidewater_silverside.
