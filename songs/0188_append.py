"""心予報 APPEND"""
from song import *
e = start()
# 5.75, 70.75, 74.75: stationary traces each 1/32 after the taps.
# Keep the two short holds in each pair separate for the hand change.
# 20.25, 21.0625: plain taps followed by traces every 1/16 along the
# guides. The left hand turns back and the right hand slides out.
# Follow both on the floor, leaving the other hand's taps at the ends.
assert len(e.c.lines) == 2
e.c.lines.clear()
for m, key in ((20.25, 0), (20.5, 0), (21.0625, 5), (21.25, 13)):
    e.cut(m, key)
e.slide((20.25, 0, 3), (20.375, 5, 3, False), (20.5, 0, 3))
e.slide((21.0625, 5, 3), (21.25, 13, 3))
# 43.875, 52.875, 60.875: the two leftward taps belong to one palm,
# the rightward pair 0.21 s later to the other. Restore the left lift
# over the middle. At 64.875 both flicks use the same hand, so keep
# just the second lift at 65.
for m in (43.875, 52.875, 60.875):
    e.air(m, 6, 'AUL')
# 52.5, 56.5, 60.5: strike the inner pair with free fingers while
# holding the full outside curve. The overlaps come from the source.

# 7: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x in ((7.375, 0), (7.625, 12)):
    e.line(m, x, m+0.25, x)
# 16: keep the right hand up from the flick to the next tap while the
# left plays the run.
e.line(16.9375, 8, 17.3125, 11)
# 51 and 55: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((51.9375, 11, 8), (55.9375, 0, 0)):
    e.line(m, x, m+0.1875, y)
save(e, 188, 28)
