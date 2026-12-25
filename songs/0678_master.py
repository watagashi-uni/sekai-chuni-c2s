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
save(e, 678, 28)
