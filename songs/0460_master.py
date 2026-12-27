"""LEADER MASTER"""
from song import *
e = start()
e.ground()
e.flow()
# 7.875 and 55.875: one hand brings a strip to the middle as the other
# one strikes beside it and goes on outwards. Hold the inner edge of the
# first a cell short of the new head.
for m, x, edge in ((7.75, 0, 7), (55.75, 12, 9)):
    arm = e.long(m, x)
    half = (arm.tick + arm.last) / 2
    for i, (t, a, w, show) in enumerate(arm.points):
        if t <= half: continue
        lo, hi = (max(a, edge), a+w) if edge == 9 else (a, min(a+w, edge))
        arm.points[i] = (t, round(lo, 2), round(hi-lo, 2), show)

# 41 and 41.5: a tap at one edge and four traces 54 ms apart right across
# the field, over the strip the other hand holds in the middle. One quick
# swipe each way: a flick on every trace.
for m, xs, way in ((41, ((11, 5), (8, 5), (5, 6), (3, 5), (0, 5)), 'L'), (41.5, ((0, 5), (3, 5), (5, 6), (8, 5), (11, 5)), 'R')):
    e.drop(m, xs[0][0])
    e.add('TAP', m, *xs[0])
    for i, (x, w) in enumerate(xs[1:], 1):
        e.add('FLK', m+i/32, x, w, flick=way)

# 46-47: the held strip moves over from one half to the other while the
# free hand goes the opposite way along a guide, a trace where the two
# cross and a flick up at the far edge. A strip of its own with the lift
# on its end; five cells wide at the crossing, so that no two points of
# the strips are the same.
for m, xs in ((46.125, (11, 5, 0)), (46.625, (0, 5, 11)), (47.125, (0, 5, 11)), (47.625, (11, 5, 0))):
    e.cut(m, xs[0])
    e.cut(m+.25, xs[2])
    e.slide(*[(m+i/8, x, 5) for i, x in enumerate(xs)], air='AIR')
# Twice the next stroke starts where the last one went up.
e.line(46.375, 0, 46.625, 0)
e.line(47.375, 11, 47.625, 11)

# 35.375, 49.375 and 51.75: both hands are flicked up before a beat with
# nothing on it, and come down on the pair after it.
for m, m2, pairs in ((35.375, 35.75, ((0, 0), (8, 7))), (49.375, 49.625, ((0, 0), (12, 12))), (51.75, 52, ((0, 0), (8, 12)))):
    for x, y in pairs:
        e.line(m, x, m2, y)
        # A flick over half the field closes onto the narrow key.
        t, _, _, h, action = e.c.lines[-1].points[-1]
        e.c.lines[-1].points[-1] = (t, *e.any(m2, y)[1:3], h, action)

# 19: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((19.125, 0, 4), (19.875, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 23: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(23.75, 12, 24, 12)
# 31: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(31.375, 12, 31.625, 8)
save(e, 460, 28)
