"""MASTER高難易度楽曲メドレー MASTER"""
from song import *
from draft import edge
e = start()
# 22.75-24: the same six full-width accents as in the standalone
# chart. Alternate through the 75 ms rolls, lifting only at the boundaries.
for m in (23, 23.25, 23.5, 23.75):
    e.air(m, 8, '')

# 63 and 87: one hand follows the zigzag while the other sweeps back
# and forth. Keep both directions on the floor up to the double lift.
for m, keys, ways in ((63, (5, 0), 'LR'), (87, (7, 12), 'RL')):
    for i in range(4):
        n = e.note(m + i/8, keys[i % 2], ('TAP',))
        n.kind, n.flick = 'FLK', ways[i % 2]

# 101.25 and 117: the two six-step walks move one lane every 115 ms.
# Use the original boundaries so no two steps coincide. At 101.875
# the next hold already starts on key 14.
for m, lanes in ((101.25, range(5, 11)), (117, range(11, 5, -1))):
    for i, lane in enumerate(lanes):
        t = m + i/8
        n, = [n for n in e.c.notes if n.tick == e.t(t)]
        n.cell = edge(lane * 4/3)
        n.width = (14 if t == 101.875 else edge((lane + 1) * 4/3)) - n.cell

# 123: give the two outer right flicks back to the right hand while
# the left lifts on the opposite edge. At 137.25 the right hand lifts
# on the broad chord and the left on the full-width hit at 137.5.
for m in (123, 123.5, 137.25):
    e.air(m, 13)

# 150-153: the wide strokes over the staircases are original strikes.
# 154: take the zero-length critical hold as the head of the new arc.
# It opens to the strip's full width across the one-tick speed change.
e.cut(154, 8)
l = e.long(154, 8)
l.ex = True
l.points[:1] = [(l.tick, 7, 2, True), (l.tick + 1, 5, 6, False)]

# 162.25: left flick, then right on the near-centre one at 162.375.
# Each hand gets a quarter measure (492 ms) between lifts.
e.air(162.25, 2)

# 183.3125-183.8125: the centre hand is tapping between the five
# widening flicks. Lift on the last. Keep the final tremor at 257-261.5.
save(e, 674, 35)
