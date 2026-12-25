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
save(e, 717, 27)
