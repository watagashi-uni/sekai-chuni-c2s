"""Twilight Melody MASTER"""
from song import *
e = start()
# No traces and no guides in this chart: strips, taps and lifts only.

# 5, 20, 36.25, 36.5, 67.5 and 68.5: one hand reaches the middle as the
# other one strikes beside it and leaves the way it came. Read as one
# strip the second strike is gone. Hold the inner edge of the arriving
# strip a cell short of the new head; the outer edge stays on its path.
for m, x, edge in ((4, 13, 9), (19.75, 12, 9), (36, 5, 7), (36.25, 8, 9), (67.25, 13, 9), (68.25, 13, 9)):
    arm = e.long(m, x)
    half = (arm.tick + arm.last) / 2
    for i, (t, a, w, show) in enumerate(arm.points):
        if t <= half: continue
        lo, hi = (max(a, edge), a+w) if edge == 9 else (a, min(a+w, edge))
        arm.points[i] = (t, round(lo, 2), round(hi-lo, 2), show)

# 64: the middle is flicked up twice, an eighth apart, but by one hand
# and then the other: each has an outside gold key for its other beat.
e.air(64, 5)

# 8.75 and 24.5: both outside keys go up at the end of a section, with a
# beat of nothing after them. Both hands stay up until the next pair.
for m, x, y in ((8.75, 0, 5), (8.75, 12, 12), (24.5, 0, 4), (24.5, 12, 8)):
    e.line(m, x, m+.25, y)

# 48 and 81: the hands take turns to fling a strip from the middle to the
# edge and up. The one in the air comes down on its next strip while the
# other flings; the last one lands on the outside key or strip.
for m, x, y in ((48.25, 0, 7), (48.5, 12, 5), (48.75, 0, 0), (81.25, 12, 4), (81.5, 0, 8), (81.75, 12, 12)):
    e.line(m, x, m+.25, y)

# 13, 14 and 15: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((13, 0, 4), (14, 0, 4), (15, 12, 8)):
    e.line(m, x, m+0.25, y)
# 13-15 and 53-55: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x in ((13.5, 0), (15.5, 12), (53.5, 12), (55.5, 0)):
    e.line(m, x, m+0.25, x)
# 53, 54 and 55: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((53, 12, 8), (54, 12, 8), (55, 0, 4)):
    e.line(m, x, m+0.25, y)
# 78 and 79: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((78, 0), (79, 12)):
    e.line(m, x, m+0.25, x)
save(e, 445, 28)
