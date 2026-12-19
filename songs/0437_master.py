"""え？あぁ、そう。 MASTER"""
from song import *

e = start()
# m3/5: the taps start alternating one-beat turns. Each
# trace is 156 ms from the next. Follow the whole V once with
# the turning hand and leave the outside notes to the other.
# m8-9: the same hand rests on the second half of each stroke.
for m, x, mid, end in ((3, 8, 12, 8), (3.25, 0, 4, 0), (3.5, 12, 8, 12),
                       (5, 4, 0, 4), (5.25, 12, 8, 12),
                       (8.625, 0, 4, 4), (8.875, 8, 12, 12), (9.125, 4, 0, 0)):
    e.cut(m, x)
    e.cut(m + .125, mid)
    e.cut(m + .25, end)
    e.slide((m, x, 4), (m + .125, mid, 4), (m + .25, end, 4))

# m22/26/28: two sets of paired ups are only 156 ms apart.
# Keep all the gold chords, lifting both hands on each second.
# m39: three traces in a single quick rightward sweep.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(39) <= n.tick <= e.t(39.125):
        n.flick = 'R'

# m42-48: the notes under the four stationary guides are
# ordinary ground traces. Hold their starting taps throughout.
# At m44 and 46 switch sides without restriking a trace.
e.c.lines.clear()
for m, end, x in ((42, 44, 12), (44, 46, 0), (46, 47.75, 12), (48, 48.75, 0)):
    e.clear(m, end + 1/384, keys=(x, x + 4))
    e.hold(m, end, x, 4, ex=m == 42)

# m80: 33 critical traces travel twice across and back. Give
# the first trace a gold head. Keep the three sharp turns on
# the guide and lift right on the final trace flick at m81.
l = e.long(80, 13)
l.ex, l.air = True, 'AUR'
save(e, 437, 30)
