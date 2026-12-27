"""ステラ APPEND"""
from song import *
e = start()
# 57: a slide that starts on a trace: an ExTAP.
e.long(57, 2).ex = True
# 72.5, 73.5: traces along the second slide as it crosses the first. They were on the first one, which stays where it is.
for m, key, way in ((72.5, 5, (4, 7, 9, 12)), (73.5, 9, (8, 5, 3, 0))):
    first = e.long(m - .25, 1 if m < 73 else 13); second = e.long(m, key)
    first.points = [q for q in first.points if not e.t(m) < q[0] < e.t(m + .06)]
    second.points = [(e.t(m) + 8 * i, cell, 4, True) for i, cell in enumerate(way)] + [second.points[-1]]

# 88.875: follow the gold pickup to the left wall in one
# stroke. Keep the long hold on the right.
e.flick(88.9375, 3, 'L')

# 20, 22 and 45: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((20.25, 12, 8), (20.5, 0, 3), (22.25, 0, 3), (22.5, 12, 12), (45, 12, 8)):
    e.line(m, x, m+0.25, y)
# 74 and 92: keep both hands up from the releases to the next pair of
# hits.
for m, x, y in ((74.75, 0, 4), (74.75, 11, 8), (92, 0, 0), (92, 8, 12)):
    e.line(m, x, m+0.25, y)

# 39: the right tip ends as the broad four-bar slide starts.
# Strike the open side with the left and leave the taps to the right.
e.handoff(39, 0, 13)
save(e, 64, 31)
