"""超最終鬼畜妹フランドール・Ｓ MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m27.5. Each gold double starts an inward swipe. The three
# traces follow the moving hand even before it crosses centre.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(27.5) < n.tick < e.t(28):
        n.flick = 'L' if n.tick < e.t(27.75) else 'R'

# 38: each gold tap and four traces sweep inward in 71 ms.
# The longer turn at 100.5 still needs its protected head.
for m, key, way in ((38, 3, 'R'), (38.25, 13, 'L'), (38.5, 3, 'R')):
    e.swipe(m, key, way, head='CHR')
e.long(100.5, 1).ex = True
# m44-46. Each set of three ups travels from one edge to the
# other. The middle hit is 0.214 s from either outside lift.
# Match both neighbours by lifting only on the two ends.
e.air(45.5, 13)
e.air(45.6875, 8, '')

# m47.5. Four guides start on alternating sides. End each sweep
# in the middle while the opposite tap starts a fresh one.
# Keep the separate branch at 48.75. It emerges from the centre
# of the shaking slide and ends independently on the right.
e.drop(47.5, 12)
e.clear(47.5, 48)
for i in range(4):
    m = 47.5 + i/8
    run = [n for n in source.notes if n.tick == e.t(m) and not n.trace
           or e.t(m) < n.tick <= e.t(m + .125) and n.trace]
    e.slide(*((n.tick/384, *span(n.cell, n.width), n in (run[0], run[-1])) for n in run))

# m80.5. Left releases. Right follows the guide out of the
# shake across to the left and lifts on the full-width trace.
e.clear(80.5, 80.76, ('FLK',))
right = e.long(80, 13)
for n in source.notes:
    if e.t(80.5) < n.tick <= e.t(80.75):
        right.points.append((n.tick, *span(n.cell, n.width), n.tick == e.t(80.75)))
right.air = 'AIR'

# m91.1875. The first swipe moves right while the other hand
# holds the outside. The next swipe already points back left.
e.note(91.1875, 5).flick = 'R'

# m102-103. Retain both sudden expansions and both scroll
# jumps. The two hands are on the ground throughout.

# 15 and 86: bring both hands in from the outer flicks to the narrower
# chord.
for m, x, y in ((15.5, 0, 4), (15.5, 11, 8), (86.5, 0, 4), (86.5, 12, 8)):
    e.line(m, x, m+0.25, y)
# 35: carry the left flick outwards to the next tap.
e.line(35.75, 0, 36, 0)
# 60 and 61: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((60.25, 8), (60.5, 4), (61.25, 8), (61.5, 4)):
    e.line(m, x, m+0.25, x)
# 72: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(72.25, 0, 72.5)
e.line(72.25, 11, 72.5, 12)
save(e, 503, 32)
