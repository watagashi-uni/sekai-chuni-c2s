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
save(e, 376, 30)
