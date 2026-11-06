"""turtle_px.py - chinese softshell turtle 50x22 swim, drawn BY HAND as pixel grids (handpix.py), not procedural geometry.
Photo notes (Commons, Pelodiscus / Apalone swimming): flat pancake carapace with a pale leathery margin, cream plastron sliver,
slender neck leaving the shell level then rising, narrow wedge head with the eye high and forward, tubular 1 px snorkel snout,
pale throat; thick limbs ending in broad webbed feet with 3 pale claws; front stroke = reach forward -> pull down-back ->
push back along the belly -> fold (recovery); hind feet trail back, opposite phase; stubby tail.
Layer order: hind limb, tail, neck/head (root hidden under the shell), shell, near front limb."""
from handpix import grid, sprite

# ---- shell (x 6..36, y 5..12)
def _shell():
    rows = [' ' * 7 + 'K' * 17,
            ' ' * 4 + 'KKK' + '2222' + '1' * 10 + '222' + 'KKK',
            ' ' * 2 + 'KK' + '33s33333333s33333s333333'[:23] + 'KK',
            ' ' + 'K4' + '333333s333333333s33333333'[:25] + '4K',
            'K' + 'r' * 29 + 'K',
            ' ' + 'K' + 'R' * 27 + 'K',
            ' ' * 2 + 'K' + 'p' * 28 + 'K',                  # plastron: 2 rows, longer toward the head so the neck sits on it
            ' ' * 4 + 'K' + 'q' * 25 + 'K',
            ' ' * 6 + 'K' * 24]
    return (6, 5, rows)

HEAD = (33, 5, grid("""
..........kkkk...
........kkAAhAk..
.....kkkAABBeBkkk
...kkAAABBBBBBBBk
.kkAABBBBCttkkkk.
kABBBBCtttkk.....
BBCCtttkk........
CCtkkk...........
"""))

TAIL = (3, 10, grid("""
kBB
"""))

# limbs: ONE shape (3 px arm + webbed foot, same pixel count) tilted between poses, no pale claws
FRONT = [  # near front limb: forward-down -> down -> back-down -> down
    (29, 12, grid("""
AB......
BBA.....
.BBBA...
..CBBA..
...CBBB.
....CCB.
""")),
    (29, 12, grid("""
AB..
ABB.
.BBA
.BBB
.CBB
.CCB
""")),
    (25, 12, grid("""
....AB
...ABB
..ABB.
.ABBC.
ABBC..
BCC...
""")),
]
FRONT_SEQ = (0, 1, 2, 1)

HIND = [  # near hind foot, trailing: back-down / back / down-back
    (6, 12, grid("""
....AB
...ABB
..ABB.
.ABBC.
BBBC..
CC....
""")),
    (5, 12, grid("""
.....AB
..ABBBB
ABBBCC.
BCC....
""")),
    (8, 12, grid("""
..AB
..BB
.ABB
.BBC
BBC.
CC..
""")),
]
HIND_SEQ = (1, 0, 2, 0)
HEAD_BOB = (0, 0, 1, 0)


def softshell_px(f, R, skin):
    b, rim, bel = R['body'], R['rim'], R['belly']
    pal = {'K': b[5], '1': b[0], '2': b[1], '3': b[2], '4': b[3], 's': b[4], 'r': rim[1], 'R': rim[3], 'p': bel[1], 'q': bel[3],
           'k': skin[5], 'A': skin[1], 'B': skin[2], 'C': skin[3], 't': bel[2], 'w': bel[0], 'e': (18, 16, 12), 'h': bel[0]}
    hx, hy, hrows = HEAD
    layers = [HIND[HIND_SEQ[f]], TAIL, (hx, hy + HEAD_BOB[f], hrows), _shell(), FRONT[FRONT_SEQ[f]]]
    return sprite(50, 22, layers, pal)
