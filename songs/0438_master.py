"""ハイドアンド・シーク MASTER"""
from song import *
e = start()

# m61.625: Keep the source lifts on the original hits and releases.
e.air(61.625, 4, 'AIR')

# m20: carry the lifts across the gap to the next keys.
e.line(20, 5, 20.25, 0)
e.line(20, 8, 20.25, 8)
e.line(20.5, 5, 20.75, 5)
e.line(20.5, 13, 20.75, 13)
e.line(21, 0, 21.25, 0)
e.line(21, 8, 21.25, 8)
e.line(22, 5, 22.25, 5)
e.line(22, 13, 22.25, 13)

# 24 and 57: hold both flicks up to the next chord.
for m, x, y in ((24, 4, 0), (24, 8, 12), (57.5, 0, 0), (57.5, 11, 8)):
    e.line(m, x, m+0.25, y)
# 39: hold both flicks up to the next chord.
e.line(39, 4, 39.25, 0)
e.line(39, 8, 39.25, 8)
# 66: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(66, 0, 66.25, 5)
save(e, 438, 27)
