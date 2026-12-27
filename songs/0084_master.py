"""ジャンキーナイトタウンオーケストラ MASTER"""
from song import *
e = start()
# m20 and 24. One hand follows the zigzag, the other gets
# four ups. Keep the second as well as the outer two: 310 ms
# in, 414 ms out. The third stays down between the last pair.
for m, k in ((20.625, 10), (24.625, 6)):
    e.air(m, k)

# m44. Both halves of the small ring are played, including
# the separate centre stroke and its lift. Keep the changing
# outlines of both sawteeth and the handover at 49.375.
# m60.1875. The outer taps alternate, freeing the opposite
# hand for each of the three centre flicks.

# 19 and 23: alternate the slide releases over the rests, starting on
# the right.
for m, x, y in ((19.875, 11, 13), (23.875, 0, 0)):
    e.line(m, x, m+0.25, y)
# 40 and 77: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((40.125, 12, 9), (40.375, 0, 3), (77.125, 0, 3), (77.375, 12, 9)):
    e.line(m, x, m+0.25, y)
# 43: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(43.5, 12, 43.6875, 12)
# 56: carry the right flick straight up to the next slide.
e.line(56.5, 12, 56.75, 12)
# 57: keep the right hand up from the slide release to the next tap
# while the left takes the two taps.
e.line(57.75, 8, 58, 8)
save(e, 84, 31)
