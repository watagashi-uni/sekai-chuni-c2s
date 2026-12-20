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
save(e, 477, 29)
