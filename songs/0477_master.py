"""モザイクロール (Reloaded) MASTER"""
from song import *
e = start()
# 3: let the left hand take the tap and the new left branch
# inside the expanding ribbon. Start the new hand to the left
# of centre, then keep both full widths and the split release.
e.note(3.25, 4).width = 3
arm = e.long(3.5, 5)
arm.points[:1] = [(arm.tick, 5, 2, True),
                  (arm.tick+2, *arm.at(arm.tick+2), False)]
arm.ex = True

# 33: both hands stay up until the next pair on the edges.
for x in (0, 11):
    e.kind(33.5, x, 'CHR')
    e.line(33.5, x, 34, x)

# 35 and 39: the other hand strikes its own short slide
# and lifts off it. Give the two diagonal strokes a gap.
for m, x, y in ((35.25, 0, 4), (39.25, 12, 9)):
    arm = e.long(m, x)
    arm.points[-1] = (arm.last, y, 3, True)

# 69: all three outward pairs play in one stroke each.
# 73: the final critical trace follows the contracting ribbon.
# Reaching its last relay already covers the trace.
e.cut(73.875, 0)

# 4, 6 and 8: hold both flicks up to the next chord.
for m, x, y in ((4, 0, 0), (4, 11, 7), (6, 0, 3), (6, 11, 9), (8, 0, 5), (8, 11, 12)):
    e.line(m, x, m+0.25, y)
# 24, 25 and 26: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((24.25, 0, 4), (25.25, 12, 9), (26.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 24, 25 and 27: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((24.75, 13, 8), (25.75, 0, 0), (27.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 43, 45 and 47: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((43.75, 0, 4), (45, 11, 11), (47, 0, 4), (47.5, 11, 9)):
    e.line(m, x, m+0.1875, y)
# 46: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x in ((46.25, 0), (46.75, 11)):
    e.line(m, x, m+0.25, x)
# 54 and 56: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((54.75, 5, 4), (54.75, 8, 9), (56.5, 1, 0), (56.5, 12, 11)):
    e.line(m, x, m+0.25, y)
save(e, 477, 29)
