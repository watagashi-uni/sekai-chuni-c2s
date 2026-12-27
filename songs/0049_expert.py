"""初音ミクの消失 EXPERT"""
from song import *
from draft import guard
e = start()
# 24, 42, 44 and 54: these are genuine alternating pickups
# on adjacent keys in the pre-trace chart. Keep both heads
# of each pair and all the flashing edges at 78.
# 28 and 50: carry the lifts to the first chord after each rest.
e.kind(28.75, 7, 'CHR')
e.line(28.75, 7, 29.25, 6)
e.line(50.75, 6, 51.25, 2)

# 65 and 67: the hand opposite the last curl stays up and
# comes back on the outside hit. Mirror the second landing.
for m, k in ((65.625, 1), (67.625, 13)):
    e.kind(m, k, 'CHR')
    e.line(m, k, m + .625, k)

# 81 and 89: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((81.5, 0, 4), (89.5, 11, 8)):
    e.line(m, x, m+0.375, y)
# 97-103: alternate the flicks over the rests, starting on the left.
for m, x, y in ((97.75, 4, 0), (99.75, 8, 8), (101.75, 4, 4), (103.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 114 and 115: alternate the flicks over the rests, starting on the
# left.
for m, x in ((114.75, 0), (115.75, 12)):
    e.line(m, x, m+0.25, x)
# 117, 118 and 119: alternate the slide releases over the rests,
# starting on the left.
for m, x in ((117.75, 0), (118.25, 12), (118.75, 0), (119.25, 12)):
    e.line(m, x, m+0.25, x)
# 132 and 133: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((132.25, 8, 12), (132.75, 4, 0), (133.25, 11, 11)):
    e.line(m, x, m+0.25, y)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 49, level=30)
