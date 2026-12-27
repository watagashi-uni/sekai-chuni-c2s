"""我儘姫 MASTER"""
from song import *

e = start()
# m23: ordinary taps lead two parallel trails of traces, first
# left and then right. Each hand stays down for 238 ms. Follow
# the first trace with a visible step, then the same edge to
# the last trace. Only the separate up after each pair is AIR.
for m, start_x, sign in ((23.125, 5, -1), (23.625, 0, 1)):
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(m)]
    e.clear(m, m + .13)
    for x in (start_x, start_x + 8):
        e.glide(3, (m, x), (m + 1/24, x + sign), (m + 1/8, x + 4*sign))

# m5/9/65/69: two double ups 238 ms apart. Keep all ground
# notes and lift both hands on the second pair. At m12.5 the
# same gap separates the two right ups. Keep the later one.

# 11, 45 and 71: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((11.5, 12, 8), (45, 4, 0), (71.5, 0, 4)):
    e.line(m, x, m+0.25, y)
# 28 and 32: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((28, 12), (32, 0)):
    e.line(m, x, m+0.25, x)
# 40: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(40.125, 12, 40.25, 12)
# 44: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(44.25, 0, 44.5, 0)
# 44: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(44+17/24, 0, 44.875, 0)
# 45: carry the right slide release inwards to the next tap.
e.line(45.25, 12, 45.375, 8)
# 45: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(45.5, 12, 45.6875, 8)
save(e, 376, 30)
