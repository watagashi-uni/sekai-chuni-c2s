"""こわれちゃった！！ APPEND"""
from song import *
e = start()
T = e.t


def straight(l, cell=None, w=None):
    """A long note held still where it starts, up to where it ends."""
    t, a, b = l.points[0][:3]
    a, b = (a if cell is None else cell), (b if w is None else w)
    l.kind, l.points = 'HLD', [(t, a, b, True), (l.last, a, b, True)]


# 1-1.5: a tap in the middle (a hold of 2 ticks) and two full-width slides without heads that glitch
# all over the field every few ticks, ending under a full-width critical trace: two flat hands. Two
# holds, a half each, the tap their heads; the trace on their ends is the ends.
e.drop(1, 8); e.drop(1, 8); e.cut(1, 8); e.cut(1.5, 8)
e.hold(1, 1.5, 0, 8); e.hold(1, 1.5, 8, 8)

# A critical tap on the head of a slide without a head, on the same keys: one ExTAP head (14.375,
# 36.5, 72). 21-22.5: the same with a tap (a hold of no length) under each swish to the right.
for m, key in ((14.375, 8), (36.5, 5), (72, 8)):
    e.cut(m, key); e.long(m, key).ex = True
for m in (21, 21.5, 22, 22.5): e.cut(m, 6)
# A critical trace that only marks the end of a slide: the hand is there already. A tail, no ExTAP.
for m, key in ((17.75, 14), (18, 14), (48.2083, 8), (48.75, 8), (66.875, 4)): e.cut(m, key)
# 20.5, 24.5: a hold that ends under a trace flick up on the same keys: the hand lifts off the hold.
# An AIR on its end, not a FLK on the tail.
for m, key in ((20.5, 9), (24.5, 6)):
    e.cut(m, key); e.long(m, key, end=True).air = 'AIR'

# 20.75-22.75: the left hand's slide kicks its edge to the right at each swish of the other hand and
# springs back: an effect. Straight on once it is 7 keys wide.
l = e.long(20.5, 5); l.points = [q for q in l.points if q[0] <= T(21) + 1] + [(l.last, 0, 7, True)]
# 27.75, 29-29.875: short slides that zigzag a key to and fro every few ticks (arrowheads): held
# still. The chain at 29.5-29.75 stays a key apart as in PJSK (7-9, not 7-10 against 9-12).
straight(e.long(27.75, 8))
for l in [l for l in e.c.longs if T(29) <= l.tick <= T(29.8)]:
    straight(l, *((7, 2) if l.tick == T(29.599) else (None, None)))

# 38.25-39: the right hand holds the long slide from 35 and strikes the critical tap beside it; the
# critical slide under that tap only runs back into the held one (no head of its own): gone, the
# tap stays. At 38.5 that slide and a new one cross over to the far sides, twitching at the crossing
# (an effect), and both flick up at 39. Straight, each to its own side, both with an AIR.
e.c.longs.remove(e.long(38.25, 9))
big = e.long(35, 14)
big.points = [q for q in big.points if q[0] <= T(38.5)] + [(T(38.75), 12, 4, False), (T(39), 8, 8, True)]; big.air = 'AIR'
l = e.long(38.5, 10); l.points = [l.points[0], (T(38.75), 0, 4, False), (T(39), 0, 8, True)]

# 43: two slides at the edges and a tap between, then taps between the slides: a hand on each slide,
# the middle for the thumbs (docs/charting.md 7). check.py counts 3 hands at 43.0; they are two.
# check.py's notes on long notes (12-17, 21-22, 26, 44-48) are PJSK's: a hand holds a slide that grows
# wide, or a short hold, and plays beside its thumb with the other fingers on its half; the wide taps at
# 44.625, 46.625, 48.625 lie over the other hand's hold and are struck on their free keys.

# 59.5: one critical tap starts two slides inside the two at the edges, which open to the edges and
# close again, all four flicking up at 59.75: a hand a side. The tap is their two heads, a half each.
e.cut(59.5, 8)
for l in [l for l in e.c.longs if l.tick == T(59.5) and l.points[0][1:3] == (6, 5)]:
    l.points[0] = (T(59.5), *((6, 2) if l.points[-1][1] < 8 else (8, 3)), True); l.ex = True

# 71, 85.5: two flicks up 0.24 s before the same hand flicks up again. 71: the right hand is free
# and takes the middle one; 85.5: it is not (it plays at 85.56), so only the last stays.
e.air(71, 1, ''); e.air(71, 5, 'AIR')
e.air(85.5, 1, '')

# 72-73: lines drawn up the steps of the held slide: along the long note, gone.
e.c.crushes = [z for z in e.c.crushes if not T(72) <= z.tick < T(73)]
# 73.5-74: two sweeps over the field, a trace each 0.04 s, the first plain, the second critical,
# tied together by guides in an X. They start from no flick: no AIR lines. Each hand sweeps its half
# twice (left 73.5, right 73.625, left 73.75, right 73.875); FLK for the plain traces, CHR for the
# critical ones (TAP where 2 keys). The guides under the keys are not drawn.
e.c.lines = [l for l in e.c.lines if not T(73.5) <= l.points[0][0] < T(73.6)]
e.c.crushes = [z for z in e.c.crushes if not T(73.5) <= z.tick < T(74)]
e.clear(73.505, 74); e.cut(73.5, 1)
TILES = ((0, 3), (3, 2), (5, 3), (8, 3), (11, 2), (13, 3))
for i, (cell, w) in enumerate(TILES):
    e.add('FLK', 73.5 + i / 24, cell, w, flick='R')
    e.add('CHR' if w > 2 else 'TAP', 73.75 + i / 24, cell, w)
# 77.75: a critical tap and three critical traces up a guide to the right, as at 77.5 just before:
# the same, a CHR and FLKs (draft made this one an AIR line, but it starts from no flick).
e.c.lines = [l for l in e.c.lines if l.points[0][0] != T(77.75)]
for m, cell, w in ((77.8125, 3, 5), (77.875, 5, 6), (77.9375, 8, 5)): e.add('FLK', m, cell, w, flick='R')
n = e.note(78, 13); n.kind, n.flick = 'FLK', 'R'

# 90-91.5: one critical tap starts two slides on the same keys that wobble in a mirror over the whole
# field (an effect), then leap to the right edge (held to 91.25) and the left (to 91.5) under critical
# traces that mark their ends. A half of the tap each, held still on its half, then the leap (in 2
# ticks, as draft.py writes one); the traces are their tails. compare.py: PJSK's wobble leaves the
# half a quarter of the time (held 75%), which is the effect taken out.
e.cut(90, 8)
a, b = e.long(91.25, 13, end=True), e.long(91.5, 2, end=True)
a.points = [(T(90), 8, 3, True), (T(90) + 8, 8, 4, False), (T(91), 8, 4, False), (T(91) + 2, 12, 3, False), (T(91.25), 12, 3, True)]
b.points = [(T(90), 5, 3, True), (T(90) + 8, 4, 4, False), (T(91), 4, 4, False), (T(91) + 2, 1, 3, False), (T(91.5), 1, 3, True)]
for l in (a, b): l.kind, l.ex = 'SLD', True
e.cut(91.25, 13); e.cut(91.5, 2)
save(e, 814, 37)
