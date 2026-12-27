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

# 10, 12 and 18: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((10.5, 5, 4), (12.5, 8, 8), (18, 11, 11)):
    e.line(m, x, m+0.25, y)
# 20: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(20.5, 0, 20.6875, 3)
# 39: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(39, 8, 39.1875, 8)
# 39: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(39.375, 1, 39.6875, 1)
# 39: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(39.875, 8, 40.125, 8)
# 43 and 45: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((43, 11, 8), (45, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 47: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(47, 8, 47.25, 11)
save(e, 717, 27)
