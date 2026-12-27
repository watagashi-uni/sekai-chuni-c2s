"""その絵の名前は MASTER"""
from song import *
e = start()

# 31.5: each centre gold tap sends three unjudged copies of one
# arc to the edge. Two coincide exactly and one ends a tick early.
# Follow the complete curve once, lifting on the actual outer trace.
for m, x in ((31.625, 12), (31.75, 0)):
    e.cut(m, x)
    start = m - 1/8
    e.cut(start, 4)
    arc_note = e.long(m, x, end=True, slack=0)
    copies = [l for l in e.c.longs if l.points[0][:3] == (e.t(start), 4, 8)]
    assert len(copies) == 3 and arc_note in copies
    e.c.longs = [l for l in e.c.longs if l is arc_note or l not in copies]
    arc_note.ex, arc_note.air = True, 'AIR'

# m14: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(14, 0, 14.125)
e.line(14, 11, 14.125)
e.line(18, 0, 18.125)
e.line(18, 11, 18.125)
e.line(26, 0, 26.125, 7)
e.line(26, 9, 26.125)

# m42: narrow toward the walls and stay there. The right
# hand continues from the previous strip, the left strikes.
e.clear(42.125, 43.2, kinds=('FLK',))
for x, y, z in ((0, 0, 0), (9, 12, 13)):
    e.carry(42, x, (42.125, y, 4), (42.25, z, 3), (43.1875, z, 3))

# 9, 10 and 11: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((9.75, 0), (10.75, 12), (11.75, 0)):
    e.line(m, x, m+0.25, x)
# 12: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(12.25, 12, 12.375, 8)
# 14, 18 and 23: sustain the hold releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((14.75, 4), (18.75, 9), (23.75, 12)):
    e.line(m, x, m+0.125, x)
# 15 and 19: alternate the hold releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((15.75, 5, 4), (19.75, 8, 9)):
    e.line(m, x, m+0.25, y)
# 32, 33 and 40: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((32.75, 11, 8), (33, 0, 4), (33.5, 11, 8), (40.75, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 34 and 38: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((34, 0, 0), (38, 8, 11)):
    e.line(m, x, m+0.25, y)

# 22-23: trace heads take the hand a few keys in and back in three
# ticks each. Keep the pause between them and let the opposite hand
# strike. The last strip lifts from the edge.
for m, edge, inside in ((22.375, 12, 9), (22.875, 0, 3), (23.375, 12, 9)):
    e.lead_in(m, edge, 3, inside)
    e.lead_in(m+1/16, inside, 3, edge, tail=True)
save(e, 597, 26)
