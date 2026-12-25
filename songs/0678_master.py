"""金時計 MASTER"""
from song import *
e = start()
e.flow()

# m10/14: the trace head carries the short hold into the arc.
for m, x in ((10.5, 1), (14.5, 12)):
    a, b = e.long(m, x, end=True), e.long(m, x)
    a.kind = 'SLD'
    a.points += b.points[1:]
    a.air = b.air
    e.c.longs.remove(b)

# m22.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(22.25, 0, 22.5, 0)
e.line(22.25, 11, 22.5, 11)
e.line(43, 0, 43.25)
e.line(43, 9, 43.25, 11)
save(e, 678, 28)
