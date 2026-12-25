"""Ribbon MASTER"""
from song import *
e = start()
# m18.75: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m17-19: keep each outward swipe opposite the held trace.
for m, x in ((17.5, 12), (18.5, 0), (19.5, 12)):
    e.cut(m, x)
# m42: one lift where the two paths meet.
e.cut(42.5, 8)
e.long(42.5, 8, end=True).air = 'AIR'

# m44.0625: carry the lifts across the gap to the next keys.
e.kind(44.0625, 5, 'CHR')
e.line(44.0625, 5, 44.25, 7)
e.kind(46.0625, 5, 'CHR')
e.line(46.0625, 5, 46.25, 5)
e.kind(48.0625, 4, 'CHR')
e.line(48.0625, 4, 48.25, 5)
e.kind(50.0625, 11, 'CHR')
e.line(50.0625, 11, 50.25, 12)
save(e, 717, 27)
