"""そうだった！！ MASTER"""
from song import *
e = start()
# m33-34. Seven single pulses alternate between hands, then
# both hands play together. Keep the individual short strips.
# m44 and 78. Two curved strokes complete the question mark,
# with both hands flicking inward above the separate dot.
# m56-67. Preserve the moving teeth and the stationary shakes,
# including the single hits on the opposite side.

# 12: hold both lifts up to the next chord.
e.line(12.25, 0, 12.625, 0)
e.line(12.25, 12, 12.625, 12)
# 14, 18 and 22: alternate the slide releases over the rests, starting
# on the right.
for m, x, y in ((14.375, 11, 8), (18.375, 0, 5), (22.875, 8, 8)):
    e.line(m, x, m+0.25, y)
# 14 and 18: alternate the flicks over the rests, starting on the left.
for m, x in ((14.875, 0), (18.875, 8)):
    e.line(m, x, m+0.25, x)
# 15 and 23: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((15.375, 8, 8), (23.375, 0, 4)):
    e.line(m, x, m+0.375, y)
# 51, 72 and 73: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((51.5, 8, 12), (72, 8, 12), (72.25, 0, 0), (73, 0, 0), (73.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 66: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(66.375, 12, 66.625, 13)
save(e, 165, 31)
