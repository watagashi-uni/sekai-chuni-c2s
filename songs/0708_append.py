"""幽玄ノ乱 APPEND"""
from song import *
e = start()
# The stairs of 2-lane keys at 0.05 s a step (12.5-19.5, 33.5, 35.5, 37.75, 89.5, 110, 141) stay as
# narrow and as far apart as PJSK has them.
# 50: a tap that opens into two lines: their heads are the tap
e.cut(50, 8)
# 56: five long notes lift together, each with its AIR: the trace laid over all of them is that end
e.cut(56, 8)
# 98.375: a critical tap with a hold going on from it, the same keys: the head of the hold
n = e.note(98.375, 8); l = e.long(98.375, 8)
e.c.notes.remove(n); l.points = [(t, n.cell, n.width, True) for t, *_ in l.points]; l.ex = True
# 98.5 and 99.25: the 50 ms traces start on real taps opposite
# the diagonal. Both paths stay down. Swap at the central hold
# and spread to the edges again, lifting only the middle at 99.75.
for m, x, y in ((98.5, 11, 0), (99.25, 0, 11)):
    e.c.lines = [a for a in e.c.lines if a.points[0][0] != e.t(m)]
    e.cut(m, x)
    e.cut(m+.5, y)
    e.slide((m, x, 5), (m+.25, 5, 6), (m+.5, y, 5))

# 43: keep the left hand up while the right follows both
# strips for a bar. Land on the outside of the new left pair.
e.line(43, 0, 44, 0)
save(e, 708, 36)
