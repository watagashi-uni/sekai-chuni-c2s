"""needLe MASTER"""
from song import *
e = start()
# 23: the right up stays over the outside. The left takes
# the pickup at 23.875 before the right lands on the downbeat.
e.line(23.375, 13, 24, 13)
# 41: the isolated middle up lands on the outer gold accent.
e.kind(41.5, 7, 'CHR')
e.line(41.5, 7, 42, 13)

# 37, 45-46, 52 and 59: 79 ms from a moving tip to a nearby
# strike. Retain each attack without penalising the follow-through.
for m, x in ((37.6875, 9), (45.75, 5), (46.75, 7),
             (52.9375, 5), (59.8125, 7)):
    e.kind(m, x, 'CHR')

# 62: both outside holds lift together through the same short
# rest before the single shaking arm enters in the middle.
for x, target in ((1, 5), (14, 8)):
    e.line(62, x, 62.375)
    e.c.lines[-1].points[-1] = (e.t(62.375), target, 3, 5, True)
e.long(62.375, 7).ex = True

# 46 and 47: alternate the flicks over the rests, starting on the left.
for m, x in ((46, 0), (47, 12)):
    e.line(m, x, m+0.375, x)
# 48: sustain the central flick over the rest and land on the slide.
e.line(48, 4, 48.25, 5)
save(e, 63, 29)
