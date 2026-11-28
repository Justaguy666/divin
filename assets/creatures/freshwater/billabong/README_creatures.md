# Billabong - creature style (prefix `bb_`)

Biome look: a northern-Australian tropical billabong (oxbow waterhole) - tea-and-teal water over red-ochre sandy clay, paperbark
and pandanus roots, giant waterlilies. The roster gathers the region's freshwater fauna: rainbowfish, blue-eyes, glassfish,
gudgeons and a hardyhead; grunters, archerfish, the mouth almighty, bony bream, eel-tailed and fork-tailed catfish, longtom and
garfish, barramundi, saratoga, tarpon, the lungfish and the freshwater sawfish; on the floor the freshwater whipray, the sleepy
cod, cherabin, glass shrimp, redclaw, the common yabby, the tadpole shrimp, a river snail and four turtles.

**Status (26 Nov 2026): remake v3, installed.** All 41 creatures were redrawn and checked against
`.agents/rules/creature_style_standard.md` in 7 batches approved by Khoi (`.agents/tools/handdraw/remake_v3_bb1.py` .. `bb7.py`).
Fish: v3 volume renderer, every fin shown (`paired.py`); the archerfish are wedges with a gentle arch; the lungfish paddles sweep
back; the sawfish is the biome showpiece (72x26).  The Arafura file snake is replaced by the SLEEPY COD (no snakes in the game).
Floor animals (move sheets, rows move + idle, lowest pixel on the last row): the whipray keeps a still body and undulates only its
belly; turtles follow the approved `crawl_turtle` (low shell, short slim legs, small head on a deep neck); crayfish, prawns, the
tadpole shrimp and the snail each have their own build.  The sizes in the tables below are current; the notes on rendering and
sheets further down describe the October 2026 pass and are history.

In October 2026 every creature was redrawn from scratch following the BW workflow
(`assets/creatures/freshwater/blackwater/README_creatures.md`), with the species names as the only input: no earlier bb sprite,
size, texture or colour was used.

## Lighting and palette (applied while drawing, not as a post grade)
- Shadows lean to deep tea-teal (#1a2824), midtones take a faint red-ochre clay cast (#b08060, about 7%), highlights lean to warm
  sun-bleached sand (#f6ecd2).
- Bodies lean to silver, olive, brass and warm browns; signature colours are ungraded (rainbowfish stripes and red fin margins,
  blue-eye irises and banded fins, gudgeon red and blue fin bands and purple spots, spangled perch rust spots, barramundi amber-red
  eye, saratoga red scale crescents, salmon-tailed catfish tail, cherabin blue claws, redclaw red claw margin, Mary River turtle
  algae).
- Translucent fins are tinted toward pale water-sage (#c4d2c0, about 35%) with alpha falling from about 185 at the base to about
  110 at the edge; fin rays are darker strokes every second pixel (every third on the long rainbowfish fins), including the
  leading edge.

## Rendering (matches the BW reference)
- Body value: brightest in the upper third, slightly darker toward the back edge and the ends, stepping darker toward the belly in
  4-5 contour-following bands.
- Outline: a darker shade of the colour just inside each edge pixel, tinted toward #121c18; lit top edge, darker sides, darkest
  belly edge with the row above it pulled down. Stair-corner nubs are removed.
- Markings are flat colours or a fixed number of body tones darker; fish eyes are a warm highlight over a dark pupil with iris
  pixels behind and a dark socket below.
- Pelvic fins hang below the belly (from this biome on the shared fin builder no longer folds them up into the body).
- Special cases: the sawfish rostrum carries 1 px rostral teeth standing just outside its edges; the bony bream and tarpon
  trailing dorsal ray is a single fine filament; the whipray is a flat disc seen slightly from above, thick at the head end and
  thin at the wing margins, which ripple; the glass shrimp is made see-through after rendering (body alpha about 130, outline
  about 190, the black eye stays opaque).

## Sheets
- Swimmers: 6 rows E, SE, SW, W, NW, NE x 4 frames (A-B-A-C); tilt 18-25 deg (small), 12-15 deg (deep-bodied), 8-10 deg (long fish).
- Crawlers: 4 rows walk_R, walk_L, idle_R, idle_L (the snail uses crawl_R, crawl_L, idle_R, idle_L); every frame touches y = H-1.
- Frame sizes come from each animal's anatomy plus its tilt; see `bb_<name>_<swim|crawl>_<W>x<H>_4f.png`. Every sheet has a
  matching `bb_<name>.aseprite` (one layer, one tag per row, 0.12 s frames).

## Roster (41 species: 29 swimmers, 12 floor animals)

| Group | Species (frame) |
|---|---|
| Small swimmers | checkered rainbowfish 36x26, western rainbowfish 36x24, exquisite rainbowfish 32x22, black banded rainbowfish 34x22, delicate blue eye 28x18, pacific blue eye 30x20, spotted blue eye 28x20, sailfin glassfish 32x24, empire gudgeon 32x22, purple spotted gudgeon 34x20, midgleys carp gudgeon 30x20, fly specked hardyhead 32x20 |
| Medium and large swimmers | spangled perch 42x24, banded grunter 42x24, sooty grunter 46x28, seven spot archerfish 44x28, primitive archerfish 40x24, mouth almighty 38x24, bony bream 42x26, hyrtls tandan 46x18, rendahls catfish 40x16, salmon tailed catfish 60x24, freshwater longtom 60x16, snub nosed garfish 44x16, barramundi 60x28, northern saratoga 60x24, oxeye tarpon 56x26, australian lungfish 62x22, freshwater sawfish 72x26 |
| Bottom crawlers (ray, sleepy cod, prawns, crayfish, yabby, snail, turtles) | freshwater whipray 56x14, sleepy cod 46x18, cherabin 56x18, glass shrimp 30x12, tadpole shrimp 32x10, redclaw crayfish 52x18, common yabby (Cherax destructor) 46x18, notopala river snail 24x16, northern snake necked turtle 50x14, northern snapping turtle 40x16, pig nosed turtle 40x14, mary river turtle 42x16 |

## Species notes and scene tuning
| Species | Sheet | Band / speed | Defining features |
|---|---|---|---|
| checkered rainbowfish | swim 36x26 | y 40-200, speed 24 | Melanotaenia splendida inornata: deep arched rainbowfish, silvery-olive to golden with a dark edge on every scale (a checkered look), faint orange stripes, yellowish fins with red margins |
| western rainbowfish | swim 36x24 | y 40-200, speed 24 | Melanotaenia australis: yellow-silver with a dark mid-lateral stripe and thin orange-red stripes between the scale rows, red fins |
| exquisite rainbowfish | swim 32x22 | y 30-190, speed 26 | Melanotaenia exquisita: slender, iridescent blue-silver, a black mid-lateral stripe, fins yellow with red margins |
| black banded rainbowfish | swim 34x22 | y 50-210, speed 24 | Melanotaenia nigrans: olive-brown back, golden sides, a bold black band along the middle, fins yellow to red with a dark edge |
| delicate blue eye | swim 28x18 | y 0-90, speed 24 | Pseudomugil tenellus: tiny translucent golden-olive fish with a bright blue upper eye, yellow-and-black edged fins in males |
| pacific blue eye | swim 30x20 | y 0-100, speed 24 | Pseudomugil signifer: golden-yellow little fish with a blue eye, males with long dorsal and anal fins banded black and yellow |
| spotted blue eye | swim 28x20 | y 0-110, speed 22 | Pseudomugil gertrudae: yellowish body with dark-edged scales, blue eye, yellow fins covered in black spots |
| sailfin glassfish | swim 32x24 | y 60-210, speed 18 | Ambassis agrammus: deep compressed glassy fish, translucent silver body with the dark spine showing through, a tall spiny "sail" dorsal edged dark, silvery belly and gill |
| empire gudgeon | swim 32x22 | y 120-245, speed 16 | Hypseleotris compressa (male): compressed gudgeon, dark olive body with golden flecks and orange-red spots, two dorsals and an anal banded red with blue-white edges |
| purple spotted gudgeon | swim 34x20 | y 190-256, speed 12 | Mogurnda adspersa: stout purple-brown gudgeon with rows of red-orange and blue-violet spots, dark streaks below the eye, fins with red-orange edges and blue lines |
| midgleys carp gudgeon | swim 30x20 | y 130-245, speed 16 | Hypseleotris sp. (Midgley's): small translucent olive-tan gudgeon, faint dark marks along the side, males with orange-red dorsal and anal fins edged white |
| fly specked hardyhead | swim 32x20 | y 0-120, speed 28 | Craterocephalus stercusmuscarum: slim silvery-green fish peppered with dark "fly specks", a bright silver stripe along the side, two small dorsal fins |
| spangled perch | swim 42x24 | y 60-230, speed 20 | Leiopotherapon unicolor: hardy grunter, silvery-olive peppered with small rust-brown spots (spangles), dusky fins |
| banded grunter | swim 42x24 | y 70-230, speed 18 | Amniataba percoides: silvery-yellow grunter with six to eight dark vertical bars and a black blotch on the spiny dorsal |
| sooty grunter | swim 46x28 | y 110-245, speed 16 | Hephaestus fuliginosus: big deep grunter, uniformly sooty dark brown to black, thick lips, dark fins |
| seven spot archerfish | swim 44x28 | y 0-90, speed 18 | Toxotes chatareus: flat-topped archerfish with a big eye and upturned mouth, silvery white with six or seven black blotches along the upper side (big and small alternating), dorsal set far back over the anal |
| primitive archerfish | swim 40x24 | y 0-100, speed 18 | Toxotes lorentzi: slimmer archerfish, olive-gold with rows of small dark spots along the upper side, dusky dorsal and a dark band at the tail base |
| mouth almighty | swim 38x24 | y 150-250, speed 10 | Glossamia aprion: cardinalfish with a huge head and mouth, mottled yellow-brown, dark streaks radiating from the eye, two dorsals, rounded tail |
| bony bream | swim 42x26 | y 30-200, speed 24 | Nematalosa erebi: deep compressed herring, dark back, silvery sides with faint lines, a dark spot behind the gill, blunt snout, deeply forked tail, a trailing filament on the last dorsal ray |
| hyrtls tandan | swim 46x18 | y 200-258, speed 12 | Neosilurus hyrtlii: eel-tailed catfish, body tapering to a point with one continuous fin round the tail, four pairs of barbels, grey-brown to yellowish, short spined first dorsal, no adipose |
| rendahls catfish | swim 40x16 | y 200-258, speed 12 | Porochilus rendahli: small eel-tailed catfish, translucent pinkish-brown, long low fin fringe round the tail, short barbels |
| salmon tailed catfish | swim 60x24 | y 180-256, speed 16 | Neoarius graeffei: fork-tailed catfish, blue-grey back and silver sides, bony head shield, salmon-pink tail, adipose fin, three pairs of barbels |
| freshwater longtom | swim 60x16 | y 0-60, speed 18 | Strongylura krefftii: needlefish with both jaws drawn out into a long toothed beak, olive-green back, silver sides with a dark stripe, dorsal and anal set far back |
| snub nosed garfish | swim 44x16 | y 0-70, speed 22 | Arrhamphus sclerolepis: halfbeak with only a short lower-jaw beak (snub-nosed), silvery-green with a dark stripe along the side, dorsal set far back |
| barramundi | swim 60x28 | y 80-240, speed 20 | Lates calcarifer: big silver-grey perch with an olive-bronze back, concave head profile, big mouth, glowing amber-red eye, two dorsals (spiny and soft), rounded tail |
| northern saratoga | swim 60x24 | y 0-90, speed 18 | Scleropages jardinii: long bony-tongue fish, gold-olive with a red-orange crescent on each of its big scales, upturned mouth with two small chin barbels, dorsal and anal set far back, large pectorals |
| oxeye tarpon | swim 56x26 | y 20-180, speed 24 | Megalops cyprinoides: bright silver tarpon with a blue-green back, a very big eye, upturned lower jaw, deeply forked tail and a long trailing filament on the last dorsal ray |
| australian lungfish | swim 62x22 | y 200-256, speed 10 | Neoceratodus forsteri: heavy, elongated living fossil, olive-brown with scattered dark spots, big scales, paddle-shaped lobed pectoral and pelvic fins, a pointed tail edged by one continuous fin, pale orange-pink belly |
| freshwater sawfish | swim 72x26 | y 200-256, speed 12 | Pristis pristis: shark-like ray with a long flat saw-snout lined with teeth, yellow-brown to olive-grey, flat head, two big dorsal fins, large pectoral fins, shark-like tail |
| freshwater whipray | move 56x14 | floor, speed 6 | Urogymnus dalyensis: a flat lens-shaped disc resting on the mud, sandy brown with faint freckles, a raised eye and spiracle, a pale underside; a thick tail joined under the rear of the disc, tapering to a whip with a flush sting. The body stays still; only the belly undulates (0-2 px rows added under the disc along a sine wave) and the whip tip sways |
| sleepy cod | move 46x18 | floor, speed 6 | Oxyeleotris lineolata: the big northern sleeper that lies still on the bottom; long heavy body, broad flat head, big mouth with a jutting lower jaw, small high eyes; olive-brown to bronze with dark mottling and thin dark lines along the scale rows, paler belly; two rounded dorsals, rounded anal and tail, fins finely spotted. Replaces the Arafura file snake (no snakes in the game, Khoi 26 Nov 2026) |
| cherabin | move 56x18 | floor, speed 8 | Macrobrachium spinipes (giant freshwater prawn): arched translucent olive-blue body, long toothed rostrum, banded abdomen ending in a tail fan, very long slender blue second claws held forward, long whip antennae, thin walking legs and swimmerets |
| glass shrimp | move 30x12 | floor, speed 8 | Paratya australiensis (glass shrimp): tiny see-through shrimp with faint reddish-brown lines and a dark gut line, black eyes, short toothed rostrum, thin legs and antennae |
| tadpole shrimp | move 32x10 | floor, speed 10 | Triops australiensis: a flat olive-brown shield carapace over the front two thirds with the two eyes close together on top, a fringe of small legs beating in waves underneath, a narrow segmented abdomen ending in two long thin tail filaments |
| redclaw crayfish | move 52x18 | floor, speed 10 | Cherax quadricarinatus: smooth blue-green to olive-blue crayfish with four keels on the head, cream speckles, big blue claws with a bright red patch along the outer margin of each claw |
| common yabby | move 46x18 | floor, speed 9 | Cherax destructor: long, low, flat-bodied crayfish with a smooth low carapace, a short triangular rostrum and big smooth paddle-like claws with cream tips; dark olive-black with a paler underside (v3: its own build, not the fs brook crayfish) |
| notopala river snail | move 24x16 | floor, speed 2 | Notopala sublineata (viviparid): smooth conical shell with rounded whorls, deep sutures and thin dark spiral lines, olive-brown; round aperture with operculum, grey foot, short tentacles |
| northern snake necked turtle | move 50x14 | floor, speed 6 | Chelodina rugosa: broad, flat, oval dark brown carapace with rugose scutes (growth rings) and a ridged rim of marginal scutes, an extremely long, thick, wrinkled neck nearly as long as the shell (dark above, pale cream-grey below, studded with small tubercles), a broad flat head with forward-set eyes and a pale lower jaw, cream plastron; neck folds sideways (side-necked) (Style v5: 22 colors) |
| northern snapping turtle | move 40x16 | floor, speed 6 | Elseya dentata: big olive-brown turtle with a broad, moderately domed carapace whose rear edge has 4 sharp saw-tooth serrations, a large head with a strong hooked jaw, cream-yellow lower jaw and throat streak, grey-olive skin and a cream plastron (Style v5: 20 colors) |
| pig nosed turtle | move 40x14 | floor, speed 7 | Carettochelys insculpta: grey-olive leathery shell without scutes, finely pitted, a pale rim; rests low on its plastron and rows with long paddle flippers like a sea turtle's (2 claws), a fleshy pig-like snout with round nostrils at the tip, a pale patch behind the eye (Style v5: 23 colors) |
| mary river turtle | move 42x16 | floor, speed 6 | Elusor macrurus: streamlined, elongated brown carapace carrying vivid green algae patches, distinctive green algae tuft on head crown ('punk mohawk'), a very long thick tail (70% shell length), two long fleshy barbels under the chin, olive-grey skin with a pinkish throat, cream plastron (Style v5: 28 colors) |

## Audit (`.agents/tools/creature_audit.py freshwater/billabong`)
Swimmer summary within every hint (body aspect 2.52, deep share 0.24, colours 51, L range 72.4); 0/40 dimension mismatches,
0/174 A=C mismatched rows, 0/174 edge-touching rows. The advisory flags (dE_bg on dark or olive fish, hard_step on bold bars and
stripes) were reviewed visually and are intended.

## Scenes
`scenes/creatures/freshwater/billabong/bb_<name>.tscn` inherit `swimmer_base.tscn` or `crawler_base.tscn` and set the sheet,
`frame_size`, `animation_fps`, `speed`, the swim `area` band (surface 0, floor about 264), `crowd_radius` and, for slow species,
`rest_time` / `move_time` / `idle_time`. The showcase is `scenes/aquarium/bb_aquarium.tscn`.
