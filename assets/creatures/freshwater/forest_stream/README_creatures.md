# Forest Stream - creature style (prefix `fs_`)

**Status (25 Nov 2026): remake v3, installed.** All 42 creatures were redrawn with the v3 volume renderer and checked against
`.agents/rules/creature_style_standard.md` in 7 batches approved by Khoi (`.agents/tools/handdraw/remake_v3_fs1.py` .. `fs7.py`;
every fish shows the fins it has, `paired.py`).  The hellbender and mudpuppy were hand-placed cluster by cluster in Aseprite
(sources and builder in `Claude outputs/salamander_aseprite/`; `remake_v3_fs6b.py` + `salamander.py` are the spine study before
them).  31 frames changed size (most were trimmed to the moderate budget: muskellunge 80x28 -> 62x22, walleye 66x28 -> 54x22,
shad 60x32 -> 46x26 ...); the sizes in the tables below are current.  Earlier style notes (v1-v5) below are history.

**Current style (Nov 2026): hand-drawn.** All 42 sheets were redrawn by hand in the pf / bw / ac style from photos of each species
(commits `b149acda`, `3c2d7d0d`, `83d14579`, `73f3ef49`), with ray-built fins (`finkit.py`: varied tails, spiny front dorsals,
adipose fins, spots / bars, barbels via `marks.py`; `26f82dc3`, `02b17ef8`). The water fish band was darkened to L ~40.6 (about
60% of the creatures are brighter than the water, as in the refs) and the props, ground and bank tiles re-toned to it (`803f85fa`).
Process and code: `.agents/rules/creature_handdraw.md`, `.agents/tools/handdraw/` (`fs_a.py` .. `fs_d.py`, `fx_extra.py` for the
lamprey and sculpin fins). The notes below (v1-v4) are history.
**Remake v2 (Nov 2026):** the hand-drawn sheets are being redone species by species in the v2 way (bw-style palette, real
body proportions, fins decided per species; `.agents/rules/creature_handdraw.md`). Done: creek chub (`remake_b1.py`, `4a3ab03f`).

Biome look: a shaded Appalachian forest stream - clear water under a leaf canopy, riffles over cobble, sun flecks breaking
through. The roster is the eastern North American stream fauna: daces, shiners and chubs, suckers, darters, sunfish and bass,
percids, pike, shad, lamprey, madtoms, sculpin, giant salamanders, crayfish, a musk turtle and a hornsnail.

In October 2026 the creatures were redrawn from scratch following the BW workflow
(`assets/creatures/freshwater/blackwater/README_creatures.md`), with the species names as the only input: no earlier fs sprite,
size, texture or colour was used. Exception, by request: the hellbender and mudpuppy keep their earlier drawings, re-mapped onto
the forest-stream colours and re-outlined with the BW outline rule (the mudpuppy's red gills stay a signature colour).

Style v2 (October 2026, after the ac / bw / pf study, as in clear spring): the roster was re-rendered with softer translucent
fins, a lighter outline and warmer highlights, and every swimmer got its own swimming gait (see "Swimming gait" below). Anatomy,
markings and colours per species are unchanged; 13 frame sizes changed with the new fin motion (madtom and stonecat became
flatter). Part-built and kept animals (salamanders, crayfish, turtle, snail) only take the warmer highlights.

Style v3 (October 2026): smoothness and fit to the water, as in clear spring. The forest stream showed the same three gaps:
bodies read as stacked horizontal stripes with uneven stair runs (13% of contour steps vs 0% in bw), several species packed fine
repeats (1 px checker scale rows, checker fin bands, barcode spots), and 45% of the fish pixels sat in the ochre / gold /
yellow-olive band between the water's own green and its complement, so many fish looked pasted onto the tank. v3 renders each
body as one volume with clean silhouettes, colours every species from colour families derived from the green water, and
redesigns every species as one memorable set (body shape + fin set + barbels / filaments + pattern + colour). Motion (the
swimming gaits) is unchanged. The hellbender and mudpuppy still keep their earlier drawings, now re-mapped onto a colour family;
the crayfish, turtle and snail keep their part-built drawings and take family colours.

Reference method (31 October 2026, all 40 species; the same pass as clear spring, see `.agents/rules/creature_workflow.md`,
"Colour and value"): the v3 rule "every creature brackets the water" below was never measured on ac / bw / pf and is no longer
used for the look. Measured on the installed fs fish it gave near-black outlines (2-38% of each fish's outline, refs ~0), backs
lit brighter than the body (up to +0.38), bellies darker than the body in 24 of 40 species and dark bodies (L down to 0.28). Each
swimmer and bottom fish was fitted to its 3 nearest-shape reference fish (`v4/fit_light.py`, straight from stage 1 with the tune
defaults; settings in `v4/params/fs.json`, fit record `fs_ref.json`): profile at the refs' own contrast, darker back, belly not
darker than the body, darker head and tail ends, fins as light as the refs' fins with clean edges, large marks slightly irregular,
near-black marks as dark shades, no water-band gap or hue steer. After: no near-black outline in any species, bellies below the body
in 6 (worst warpaint shiner -0.07, stonecat -0.06), body L 0.44-0.67 (blacknose dace and northern madtom stay darkest: their black
band / bars are the species). The hellbender, mudpuppy, crayfish, turtle and snail keep their drawings; their outlines and
near-black marks became dark shades (`PILOT_PARTFLOOR`). Colours per family, sets, frame sizes and scenes are unchanged.

Non-fish animals (31 October 2026): the hellbender, mudpuppy, two crayfish, musk turtle and hornsnail were redrawn from photos of each species in `crawl2.py` (wired into the biome
module; settings `stage: parts2` in `v4/params/fs.json`): one rounded body mass lit from the upper front, natural colour, soft
grooves instead of light / dark segment stripes, pale soft parts and thin translucent legs / antennae / tentacles, guideline eyes
with an iris ring. Their frame sizes changed (scenes rewritten; the old sheets were moved to `_gen/_to_delete`).

Style v5 Redesign Pass (November 2026, all 40 species):
- **Silhouette First & Anti-homogenization**: 100% biological silhouette profiles (`P` unique per species), completely eliminating shared archetype templates (`MIN`, `DART`, `CHUB`, `SUCK`, `DEEP`, `PERC`, `CAT`).
- **Clean Cel-Shading over Dithering**: `PILOT_DITH = 0.0` across all 40 species, abolishing 2px pepper-and-salt dithering noise and muddy texture artifacts.
- **Soft Sel-out & Lit Edge**: Outline tinting at $0.28-0.38$ relative to interior shades with lit dorsal top edge.
- **Natural Lightness & Vibrant Accents**: Preserving natural freshwater stream coloration without artificial bracketing dìm tối ($L \approx 0.50-0.85$).
- **Photo-based Crawlers**: Salamanders, crayfish, musk turtle and hornsnail generated via `crawl2.py` based on biological reference anatomy.

## Water and colour families (v3)
- The background is one leaf-green hue (OKLab hue 150) at chroma about 0.09: L 0.74 at the surface, 0.68 at mid depth, 0.58-0.50
  in the low water and 0.42-0.46 just above the floor (0.68 on average). Roots and the floor are dark moss green and brown; dark
  roots and red-brown twigs are the only warm colours in the scene.
- (v3, superseded for the look by the reference method above) Every creature brackets the water. Swimmers: lit parts +0.15 above the average water lightness, body tones -0.20 below it, the
  outline -0.40. Crawlers, measured against the floor water (L about 0.43): lit +0.17, body -0.06, outline -0.16. Swimmers of the
  bottom bands sit over darker water and start one third to one tone step lighter on their ramp (longnose dace, mudminnow, the
  darters, hog sucker, white sucker, logperch, sauger, and the madtom and sculpin on the floor).
- Hue rule: bodies are either analogous to the water (within 45 deg: moss olive, river green, pool teal) or neutral (pearl,
  charcoal); warm complements (over 110 deg: copper, rust, rose) are muted on bodies and saturated only as accents (fins,
  breasts, spots, eyes); turquoise sits at the analogous edge and is used as an accent. Gold, ochre, yellow-olive and blue (45-110
  deg from the water) are not used on bodies: the walleye's olive-gold became moss olive, the river redhorse's bronze-gold and the
  smallmouth's bronze became copper-brown, the bluehead chub's blue head became turquoise and yellow fins became pale olive or
  rust. Body chroma stays at about a third of the water's (0.34; cs 0.53, bw 0.61, ac 0.33).
- Colour families (6 tones dark to light at L 0.26 0.37 0.48 0.60 | 0.82 0.93, so body tones end below the water's average and lit
  tones start above it; generator `pal.FAM_FS`):

| Family | Tones | Use |
|---|---|---|
| G1 moss olive | #22270f #3d4324 #5b623e #7d8563 #c2c8ae #e6eadc | blacknose and longnose dace backs, redbelly dace, mudminnow, tangerine darter, stoneroller and bluehead chub backs, hog sucker, white sucker back, rock bass, logperch, walleye, sculpin, appalachian brook crayfish, musk turtle |
| G2 river green | #122a18 #2c4732 #49664f #6e8872 #b7caba #e1ebe3 | rosyside dace and warpaint shiner backs, greenside darter, creek chub and fallfish backs, longear sunfish, muskellunge |
| G3 pool teal | #0d2a26 #2a4642 #4b6360 #6f8682 #b7c9c6 #e0ebe9 | rosyside and warpaint flanks, rosyface shiner, studfish, fallfish flank, shad back, mudpuppy (one step darker) |
| N1 pearl / charcoal | #27231e #433f39 #615d56 #848078 #c7c3bd #ebe7e2 | bellies, tessellated darter, redline and fantail flanks, bluehead chub, creek chub and white sucker flanks, sauger, stonecat, lamprey, rusty crayfish |
| R1 copper | #381b10 #5d3324 #7f503f #9e7564 #cbc2bc #ebe7e4 | longnose dace and rainbow darter flanks, redline and fantail backs, stoneroller flank, river redhorse, smallmouth bass, madtom, hellbender (one step darker), hornsnail |
| R2 rust red | #460b06 #721d14 #9d3629 #c65b4c #f9aea2 #ffdfd8 | redbelly dace belly, saffron shiner, tangerine darter lower body, longear breast; red fins and fin bands, red spots |
| R3 rose | #420e1b #6d2032 #9c334b #c4576d #f8acb7 #ffdee2 | rosyside dace patch, rosyface shiner head, bluehead chub lower sides, white sucker breeding stripe |
| T1 turquoise | #002c2d #004c4d #006e6f #0f9293 #8dd3d2 #d2efee | bluehead chub head, longear cheek lines, rainbow darter bars and fins |

- Shadows lean to moss brown (#1e2c1c) and the outline tint is #121a10 (both unchanged); highlights are cool leaf-white (#eef6ec)
  instead of the warm sun-fleck cream (#f8ecbe), and midtones take a faint green cast (#88b890, about 8%). Colours not taken from
  a family (accents, eyes, a few part-built details) are fitted the same way by the generator: kept out of the water band and
  steered out of the gold / yellow-olive band.
- Signature accents keep their own colour: redbelly / saffron / tangerine reds, warpaint red snout and gill bar, rosyside /
  rosyface / bluehead rose, studfish rust chains, rainbow darter turquoise bars, redline darter red lines, bluehead chub turquoise
  head, longear breast and cheek lines, rock bass red eye, river redhorse brick-red fins, stoneroller and logperch orange fin
  bands, sculpin orange dorsal edge, walleye white tail tip, mudpuppy red gills, rusty crayfish spots and claw tips.
- Translucent fins keep the body's own hue with only a light green tint (#bcd4b0, about 15%); alpha falls from about 185 at the
  base to about 110 at the edge in fine steps of 12, and the clear membrane lightens slightly toward the free edge. Fin rays are
  sparse (about every third pixel), only about 0.09 darker than the membrane and fade out toward the edge. Clear fins get a faint
  light rim; coloured signature fins a slightly deeper rim of their own hue and a little more opacity. Fin markings (bands, spots)
  run through the margin.

## Rendering (v3: smooth, as in bw)
- One volume per body: in every column the value only falls away from the brightest pixel (upward to the back, downward to the
  belly) - no light/dark/light stripes. Deep bodies get a one-step darker inner rim. Signature patches (breasts, heads) stay at mid
  depth: never washed out, never muddy.
- Tone zones are cleaned: no 1-2 px islands or notches between tones. Near-duplicate colours are merged (OKLab distance under
  0.016), about 32 opaque colours per sprite (bw: 28).
- Silhouettes follow pixel-art curves: on each side of the crest the stair runs are ordered so the slope changes steadily
  (1-2-3-5-8, not 4-2-2-5-3); stair corners are no longer cut.
- Outline: each edge pixel is a darker shade of the colour just inside it, tinted toward #121a10; lit top edge (about 20% darker),
  sides about 38%, belly edge about 58% with the row above it pulled down.
- Markings: at most two or three motifs per species, nothing finer than 2 px except one defining line, repeats spaced at least their
  own width; no 1 px checkers. Lines that run along the body are drawn straight; spots are scattered naturally, not on a grid.
- Heads are clean: no mouth line and no dark gill line. Eyes: highlight pixel above a dark pupil, iris colour on the back side,
  a dark socket pixel under the pupil; large fish use a one-step wider eye.
- Every species is one memorable set - body shape + fin set + barbels / filaments + pattern + colour - listed in the species notes.
- Pelvic fins hang below the belly behind the pectorals.

## Sheets
- Swimmers: 6 rows E, SE, SW, W, NW, NE x 4 frames (A-B-A-C); tilt 25 deg (small), 20-22 deg (darters), 15 deg (deep), 8-14 deg (long).
  Body and markings stay fixed; only fins, tail, barbels and ribbon fins move, in the species' gait (next section); bottom fish
  flick the tail fore-and-aft so they stay on the floor. Detached 1-6 px specks are removed from every frame.
- Crawlers: 4 rows walk_R, walk_L, idle_R, idle_L (the snail uses crawl_R, crawl_L, idle_R, idle_L); the rest pose touches y = H-1.
- Frame sizes come from each animal's anatomy plus its tilt; see `fs_<name>_<swim|crawl>_<W>x<H>_4f.png`. Every sheet has a matching
  `fs_<name>.aseprite` (one layer, one tag per row, 0.12 s frames).

## Swimming gait
Each swimmer moves the way its kind swims (as in the ac / bw / pf references): which fins move, how, and the scene's
`animation_fps` come from a gait table in the sprite generator.

| Gait | Motion | fps | Species |
|---|---|---|---|
| riffle | holds station in the current: pectorals spread and flap, short quick tail beat | 9-10 | blacknose dace, longnose dace (9, bigger pectorals) |
| dart | only the caudal lobe tips flick | 10-11 | southern redbelly dace, saffron shiner, rosyface shiner (11) |
| cruise | tail-led, dorsal and anal flutter only at the rear tips | 8-10 | rosyside dace (10), central stoneroller, bluehead chub, creek chub (9) |
| tetra | tail plus the whole (coloured) dorsal and anal fins sway | 10 | warpaint shiner |
| killi | rear-set dorsal and anal swing with the tail | 8 | northern studfish |
| hover | sculls with the pectorals, rear-set fins sway as a unit | 7 | central mudminnow |
| darter | pectorals flap, dorsal margins ripple, short tail beat | 7-9 | rainbow darter, greenside darter (7, bigger pectorals), redline darter (9), tangerine darter (wider tail), fantail darter (stronger dorsal ripple), tessellated darter (7), logperch |
| sucker | hugs the bottom, big pectorals fan, slow beat | 6-7 | northern hog sucker, white sucker, river redhorse (7) |
| sunfish | soft dorsal and anal margins ripple, pectorals scull | 6-7 | longear sunfish, rock bass (6), smallmouth bass (wider tail) |
| stalker | spiny and soft dorsals ripple, tail barely moves | 6-7 | walleye (6), sauger (7) |
| power | wide tail beat, other fins quiet | 8-9 | fallfish (8), american shad |
| gar | lurks: rear-set dorsal and anal move with the tail, pectorals scull | 5 | muskellunge |
| eel | the low dorsal fins and tail ripple as one strip (the body itself does not bend) | 8 | american brook lamprey |

## Roster (42 species: 31 swimmers, 11 crawlers)
Darters live on the bottom but are swimmers in the lowest band; the madtom, stonecat, sculpin, salamanders, crayfish, turtle and
snail walk on the floor.

| Group | Species (frame) |
|---|---|
| Small minnows, topminnow and darters | blacknose dace 34x20, longnose dace 36x20, southern redbelly dace 34x20, rosyside dace 36x22, warpaint shiner 38x24, saffron shiner 34x22, rosyface shiner 36x20, northern studfish 38x24, central mudminnow 34x22, rainbow darter 32x20, greenside darter 36x22, redline darter 32x20, tangerine darter 40x24, fantail darter 32x20, tessellated darter 32x20 |
| Medium and large swimmers | central stoneroller 40x24, bluehead chub 44x26, creek chub 46x24, fallfish 50x26, northern hog sucker 46x24, white sucker 50x24, river redhorse 54x28, longear sunfish 40x30, rock bass 42x30, smallmouth bass 52x28, logperch 44x22, walleye 54x22, sauger 46x20, muskellunge 62x22, american shad 46x26, american brook lamprey 46x14, Brook trout (Salvelinus fontinalis) 52x26 |
| Bottom dwellers and crawlers | northern madtom 38x14, stonecat 46x16, mottled sculpin 38x16, appalachian brook crayfish 52x18, rusty crayfish 52x18, eastern musk turtle 32x16, mudpuppy (Necturus maculosus) 40x16, hellbender (Cryptobranchus alleganiensis) 48x14, eastern elliptio (Elliptio complanata) 24x12, big water crayfish (Cambarus robustus) 44x18 |

## Species notes and scene tuning
| Species | Sheet | Band / speed | Defining set (v3: shape / fins / barbels / pattern / colour) |
|---|---|---|---|
| blacknose dace | swim 34x20 | y 60-220, speed 26 | slender riffle minnow / moss-olive back, pearl belly / bold BLACK BAND from the snout through the eye to the tail / a rust-orange breeding stripe under the band / clear olive fins, forked tail |
| longnose dace | swim 36x20 | y 170-256, speed 22 | cylindrical riffle dweller with a long FLESHY SNOUT over the mouth / olive back, copper flank with a few dark MOTTLES / red lips and red-based pelvic fins / big paddle pectorals |
| southern redbelly dace | swim 34x20 | y 40-200, speed 26 | small minnow / moss back / TWO BLACK STRIPES (thin upper, broad lower) split by a pale cream stripe / SCARLET belly / cream fins with red-tinted pelvics |
| rosyside dace | swim 36x22 | y 40-200, speed 28 | deeper big-mouthed dace / river-green back, pool-teal silver flank / a ROSE PATCH on the lower flank / one faint dark lateral stripe / clear teal fins |
| warpaint shiner | swim 38x24 | y 30-190, speed 28 | deep silvery shiner / river-green back, pool-teal flank / the WAR PAINT - red snout and a red bar on the upper gill cover / black shoulder bar / dorsal crossed by a black band / dark tail margin |
| saffron shiner | swim 34x22 | y 40-200, speed 28 | the RED-HOT minnow - breeding male glowing rust-red over flank and every fin / dark moss back / dusky lateral stripe ending in a dark tail spot |
| rosyface shiner | swim 36x20 | y 20-170, speed 30 | slender pointed shiner / pool-teal silver / a ROSE HEAD (breeding) / one thin dark lateral line / dark stripe along the top of the back / clear teal fins |
| northern studfish | swim 38x24 | y 4-110, speed 22 | big flat-headed topminnow / pool-teal back and flank / CHAINS of rust-red spots in two rows / rust-orange fins with a dark edge / dorsal set far back |
| central mudminnow | swim 34x22 | y 170-250, speed 14 | chunky cylindrical mudminnow / dark moss olive with three faint bars / a bold BLACK BAR across the tail base / rounded fins, dorsal set far back over the anal |
| rainbow darter | swim 32x20 | y 200-258, speed 14 | the RAINBOW - copper flank crossed by four TURQUOISE bars / dark saddles on a moss back / first dorsal banded red with a turquoise edge / turquoise anal fin |
| greenside darter | swim 36x22 | y 198-258, speed 14 | big GREEN darter with a rounded overhanging snout / river-green body with five dark green V-BLOTCHES / small saddles / bright green fins |
| redline darter | swim 32x20 | y 200-258, speed 14 | pale copper darter with two continuous RED LINES along the side / four dark side blotches / two dark bars on the cheek / rust-red fins with a dark band |
| tangerine darter | swim 40x24 | y 190-256, speed 16 | the BIG darter / moss back with dark saddles / bold BLACK STRIPE of joined blotches / glowing TANGERINE-RED lower body / emarginate tail |
| fantail darter | swim 32x20 | y 204-258, speed 12 | pale pearl-tan darter with five soft bars / low first dorsal with PALE KNOBS on the spine tips / a big rounded FAN TAIL crossed by dark bands |
| tessellated darter | swim 32x20 | y 204-258, speed 12 | pale straw darter speckled with small dark TESSELLATION marks / three faint saddles / a dark TEARDROP bar under the eye / clear pale fins |
| central stoneroller | swim 40x24 | y 180-256, speed 18 | cylindrical algae scraper with a blunt snout over a hard jaw / moss back, brown-copper flank with a few dark scales / the breeding FINS - dorsal crossed by a rust-orange band and a black band, rust band on the anal |
| bluehead chub | swim 44x26 | y 80-230, speed 22 | stout chub / moss back, pearl flank / a TURQUOISE HEAD with a swollen crest (breeding) / ROSE lower sides / faint dark spot on the tail base / moss fins |
| creek chub | swim 46x24 | y 60-220, speed 24 | big-mouthed chub / river-green back, pearl flank / dusky LATERAL STRIPE ending in a black CAUDAL SPOT / a black SPOT at the front base of the dorsal / teal fins |
| fallfish | swim 50x26 | y 30-200, speed 26 | the BIG silver minnow / river-green back, pearl-teal flank / two loose rows of dark scale CRESCENTS on the upper side / plain teal fins, big forked tail |
| northern hog sucker | swim 46x24 | y 200-258, speed 14 | broad FLAT head with a concave crown, body tapering behind / olive-brown with four bold dark OBLIQUE SADDLES / huge FAN pectorals / sucker lips under the snout |
| white sucker | swim 50x24 | y 180-256, speed 16 | long cylindrical sucker with thick lips / moss back, pearl flank / a dark LATERAL BAND riding over a ROSE STRIPE (breeding) / pale fins |
| river redhorse | swim 54x28 | y 170-256, speed 16 | big heavy sucker / copper-bronze body with two loose rows of dark scale crescents / BRICK-RED tail, dorsal and anal / big head, sucker lips |
| longear sunfish | swim 40x30 | y 80-220, speed 16 | the COLOURFUL sunfish / river-green back over a rust-orange BREAST / TURQUOISE wavy cheek lines / long black EAR FLAP with a pale rim / orange flecks along the side / orange anal and pelvics |
| rock bass | swim 42x30 | y 130-240, speed 16 | deep big-mouthed panfish / dark moss-olive with two lines of dark spots / a blazing RED EYE / dark spot on the gill cover / big rounded soft dorsal and anal |
| smallmouth bass | swim 52x28 | y 60-230, speed 24 | copper-bronze bass / six faint vertical bars / three dark BARS RADIATING back from the orange eye / notched spiny + soft dorsal, emarginate tail |
| logperch | swim 44x22 | y 196-258, speed 16 | long darter with a PIG-LIKE conical snout / pale moss body / TIGER BARS alternating long and short / a rust-orange band on the first dorsal / big paddle pectorals |
| walleye | swim 54x22 | y 120-250, speed 20 | long moss-olive percid / five dark SADDLES / big pale GLASSY EYE / a black blotch at the rear of the spiny dorsal / WHITE TIP on the lower tail lobe |
| sauger | swim 46x20 | y 140-254, speed 18 | the walleye's sandy cousin / four BLOTCHY dark saddles / rows of black SPOTS on the spiny dorsal / no white tail tip / glassy eye |
| muskellunge | swim 62x22 | y 20-200, speed 16 | very long DUCKBILL pike, dorsal and anal set far back / river-green with seven dark vertical BARS / pale belly / rust-bronze fins with dark SPOTS / forked tail |
| american shad | swim 46x26 | y 20-180, speed 30 | deep silver HERRING / pool-teal back over a pearl flank / a black SHOULDER SPOT followed by a row of four smaller spots / saw-edged belly / DEEPLY forked tail |
| american brook lamprey | swim 46x14 | y 220-258, speed 10 | EEL-like lamprey with no paired fins / charcoal-grey back, pale belly / a short row of GILL PORES behind the eye / oval sucking-disc mouth / two low dorsal fins running into the tail fin |
| mudpuppy | crawl 40x16 | floor, speed 6 | Necturus maculosus: mottled granite-grey aquatic salamander, 3 pairs of fluffy bright crimson external gills fanning out like crowns, paddle tail with dark spots |
| hellbender | crawl 48x14 | floor, speed 5 | Cryptobranchus alleganiensis: giant prehistoric river salamander, broad flat head, dramatic undulating frilled lateral skin folds (lasagna folds) along flanks |
| northern madtom | crawl 38x14 | floor, speed 8 | small madtom catfish / sand-copper with THREE bold black SADDLES (under the dorsal, over the adipose, at the tail base) / dark-mottled head / a dark crescent across the rounded tail / pale barbels |
| stonecat | crawl 46x16 | floor, speed 8 | plain grey catfish with a flat head / a PALE NAPE SADDLE in front of the dorsal and a small pale blotch behind it / long low adipose KEEL running into a square tail with a PALE MARGIN / pale barbels |
| mottled sculpin | crawl 38x16 | floor, speed 6 | big FLAT head with high eyes, body tapering to the tail / olive with three dark SADDLES and soft mottling / huge FAN pectorals crossed by dark BARS / spiny first dorsal with a black spot and an ORANGE EDGE |
| Brook trout | swim 52x26 | y 50-230, speed 20 | Salvelinus fontinalis: dark olive back with yellowish vermiculation marble, flaming orange-red belly, flank with red spots ringed in blue halos, white leading edge with black stripe on lower fins |
| eastern elliptio | crawl 24x12 | floor, speed 2 | Elliptio complanata: elongated trapezoidal freshwater mussel shell in dark brown to blackish periostracum with concentric growth rings, pale muscular creeping foot |
| appalachian brook crayfish | crawl 52x18 | floor, speed 10 | stream crayfish with arched deep body / olive-brown with dark mottling / broad heavy claws with reddish fingertips / pale walking legs |
| rusty crayfish | crawl 52x18 | floor, speed 10 | brown crayfish / rusty-red spot on each side of the carapace / big claws with black band before orange fingertips / long translucent antennae |
| eastern musk turtle | crawl 32x16 | floor, speed 6 | Sternotherus odoratus (stinkpot): small high-domed smooth olive-brown shell, dark head with two distinct bright yellow stripes (above/below eye), pointed snout with chin barbels, small yellowish plastron (Style v5: 27 colors) |
| big water crayfish | crawl 44x18 | floor, speed 8 | Cambarus robustus: heavy mountain stone crayfish, robust olive-brown carapace, exceptionally wide powerful claws with large gap between curved fingers and orange-red tips, 100% static body |

## Scenes
`scenes/creatures/freshwater/forest_stream/fs_<name>.tscn` inherit `swimmer_base.tscn` or `crawler_base.tscn` and set the sheet,
`frame_size`, `animation_fps`, `speed`, the swim `area` band (surface 0, floor about 264), `crowd_radius` and, for slow species,
`rest_time` / `move_time` / `idle_time`. The showcase is `scenes/aquarium/fs_aquarium.tscn`.
