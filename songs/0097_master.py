"""霽れを待つ MASTER"""
from song import *
e = start()
# m37. The four alternating arcs share a release time with
# the opposite attack. Keep the free hand tapping throughout.
# m46.375. The accent at the moving edge needs its gold head.
# m73-77.5. The last two strips narrow to the outer edges all
# the way to the release. There is no up at the end.

# 31: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(31, 0, 31.1875, 4)
# 44 and 52: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((44, 9, 12), (52, 3, 0)):
    e.line(m, x, m+0.25, y)
save(e, 97, 31)
