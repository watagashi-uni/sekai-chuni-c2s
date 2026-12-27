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

# 2, 14 and 20: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((2, 0, 4), (14.25, 8, 8), (20.25, 0, 4)):
    e.line(m, x, m+0.375, y)
# 5: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(5.5, 0, 5.75, 4)
# 17: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(17.75, 8, 18, 8)
# 32, 36 and 38: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x in ((32.5, 12), (36.5, 0), (38.125, 0)):
    e.line(m, x, m+0.25, x)
# 43 and 45: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((43.75, 0, 0), (45.75, 13, 12)):
    e.line(m, x, m+0.25, y)
# 56-72: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((56, 12, 8), (60.5, 0, 0), (64.5, 12, 12), (68.5, 0, 0), (72.5, 12, 12)):
    e.line(m, x, m+0.25, y)
# 62: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((62, 0, 3), (62, 11, 8), (62.5, 3, 0), (62.5, 8, 7)):
    e.line(m, x, m+0.25, y)
save(e, 437, 30)
