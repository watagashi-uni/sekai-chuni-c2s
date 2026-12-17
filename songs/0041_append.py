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
save(e, 41, 26)
