"""WAVE MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 12: the other hand's tap goes along a guide through one trace to
# a flick on the far side, across the strip that comes back. One
# SLIDE; that trace is no step of the strip it happens to meet.
e.cut(12.25, 4)
e.cut(12.5, 12)
arm = e.long(12.125, 7)
arm.points = [(t, x, w, show and t != e.t(12.3125)) for t, x, w, show in arm.points]
e.slide((12.25, 4, 4), (12.3125, 8, 4), (12.5, 12, 4), air='AIR')

# 23, 24, 42-44: two wide flicks outwards an eighth apart, both of
# the same hand, with its partner on the narrow keys beside them.
# 51 and 56: the wide one just before the opposite gold lift.
for m, x, way in ((23.5, 6, 'AUR'), (24.5, 5, 'AUL'), (42.5, 5, 'AUL'), (43.5, 6, 'AUR'),
                  (44.5, 5, 'AUL'), (51.1875, 5, 'AUL'), (56.1875, 5, 'AUL')):
    e.air(m, x, way)

# 30-31: only a middle key in two bars of rest. The hands stay up:
# one comes down for that key, the other one for the next pair, and
# from there both float to 32.
e.line(30, 0, 31, 0)
e.line(30, 8, 30.875, 5)
e.line(31, 0, 32, 5)
e.line(31, 8, 32, 8)
e.long(32, 5).ex = True

# 14 and 16: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((14.25, 0), (16.25, 11)):
    e.line(m, x, m+0.25, x)
# 33-34 and 51-56: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((33.25, 8, 8), (34.25, 8, 8), (51.75, 0, 4), (52.75, 11, 8), (55.75, 11, 8),
                (56.75, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 35: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x in ((35.25, 0), (35.75, 11)):
    e.line(m, x, m+0.25, x)
# 36: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(36.25, 0, 36.5, 0)
# 38: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((38, 9), (38.25, 0)):
    e.line(m, x, m+0.1875, x)
save(e, 522, 28)
