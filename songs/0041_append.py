"""スイートマジック APPEND"""
from song import *
e = start()
# 29-32: keep the zigzags and inward curves intact. Each tap sits
# on the side that the moving pair has just left.
# 47.5: a tap and two traces step right on separate keys. Keep the
# two rightward FLKs. At 52.625 the brief marks over the paired
# slides are already trails, with no extra presses.
# 65.25: the central critical tap spans both headless arcs. Start
# them together on yellow heads and follow the two curves outwards.
e.cut(65.25, 7)
arcs = [l for l in e.c.longs if l.tick == e.t(65.25)]
assert len(arcs) == 2
for l in arcs:
    l.ex = True

# 1 and 2: sustain the flicks over the long notes on the other side.
# Land on the next hit for that hand.
for m, x, y in ((1.25, 3, 0), (1.75, 3, 0), (2.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 8 and 12: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x in ((8, 0), (8.5, 11), (12, 11), (12.5, 0)):
    e.line(m, x, m+0.25, x)
# 17, 51, 61 and 66: keep both hands up from the lifts to the next pair
# of hits.
for m, x, y in ((17.25, 3, 0), (17.25, 9, 12), (51.25, 0, 4), (51.25, 11, 8), (61, 0, 0), (61, 8, 11),
                (66.75, 0, 3), (66.75, 11, 9)):
    e.line(m, x, m+0.25, y)
# 18: both hands rise on the chord. Land the left on the hold and let
# the right finish in the air.
e.line(18.5, 4, 18.75, 4)
e.line(18.5, 8, 18.75)
save(e, 41, 26)
