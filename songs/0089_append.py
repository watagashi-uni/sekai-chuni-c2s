"""Color of Drops APPEND"""
from song import *
from draft import stroke
e = start()
# 8.5 and 50.5: two sweeps in succession over 1/32 traces. The
# draft follows both and leaves the opposite hand's lift in place.
# 39.5: keep the tap over the curve. Its right edge is free.
# 42.26-42.34: after the slowing strip ends, eight short yellow
# guides spread in matching pairs. Draw the entire figure at the
# restart, with no presses on the little drops.
for g in load_pjsk(sys.argv[1]).longs:
    if g.kind == 'GUIDE' and e.t(42.25) < g.tick < e.t(42.35):
        a, b = g.points
        e.c.crushes.append(stroke(a[0], a[1] + a[2]/2, b[0], b[1] + b[2]/2, 'YEL'))
# 49.375-49.906: three taps with two outward traces each, a short
# right-left-right swipe. Keep each pair of FLKs.
# 59: a critical tap, trace and arc on shared keys six ticks apart.
# Start one yellow slide on the tap and run through the trace.
e.cut(59, 12)
e.cut(59.015625, 11)
l = e.long(59.03125, 10)
l.points[:0] = [(e.t(59), 12, 4, True), (e.t(59) + 6, 11, 4, False)]
l.ex = True
# m45.5: both hands travel back to the left. Protect
# the right pickup just inside the incoming tip.
e.long(45.5, 9).ex = True
save(e, 89, 27)
