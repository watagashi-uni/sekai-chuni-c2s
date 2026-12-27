"""いちにのさんで APPEND"""
from song import *
e = start()
# 14-15 and 18-19: keep the three neighbouring holds and their lifts.
# One hand can take a pair. The curves at 39-40 and 43-44 do the same.
# 20.458 and 45.458: the short lead-in and the next hold use different
# fingers. Keep both starts and the simultaneous tap and lift.
# 51-54: keep the curved handoff, narrowing centre and two growing sides.

# 13 and 45: open out from the paired lifts to the next chord.
for m, x, y in ((13.5, 3, 0), (13.5, 8, 9), (45, 3, 0), (45, 8, 11)):
    e.line(m, x, m+0.25, y)
# 17 and 25: carry the left-hand flicks to the next hits while the
# right hand takes the offbeats.
for m, x, y in ((17.75, 0, 0), (25.5, 0, 4)):
    e.line(m, x, m+0.25, y)
# 20 and 45: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m in (20.625, 45.625):
    e.line(m, 5, m+5/24)
    e.line(m, 8, m+5/24, 11)
# 21 and 34: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((21.25, 8, 8), (21.5, 4, 4), (34.75, 11, 8)):
    e.line(m, x, m+5/24, y)
# 37: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(37, 0, 37.25, 4)
save(e, 292, 23)
