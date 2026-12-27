"""そこに在る、光。 MASTER"""
from song import *
e = start()
# m17.625: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m17.875: the guide ends on a flick. Lift from the strip.
e.long(17.875, 0, end=True).air = 'AIR'
e.long(19.625, 11, end=True).air = 'AIR'
e.long(21.25, 0, end=True).air = 'AIR'
e.long(21.875, 0, end=True).air = 'AIR'
e.long(23.625, 11, end=True).air = 'AIR'
e.long(33.25, 0, end=True).air = 'AIR'
e.long(41.25, 0, end=True).air = 'AIR'

# m35: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(35, 8, 35.25)
e.line(39, 0, 39.25)

# 21: carry the left slide release straight up to the next slide.
e.line(21.25, 0, 21.625, 0)
# 33-40: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((33.625, 0, 5), (34.625, 0, 5), (37.625, 8, 8), (38.625, 8, 8), (40.625, 8, 8)):
    e.line(m, x, m+0.25, y)
# 33 and 37: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((33.875, 8, 8), (37.875, 0, 5)):
    e.line(m, x, m+0.3125, y)
# 43 and 47: alternate the flicks over the rests, starting on the left.
for m, x, y in ((43, 0, 3), (47, 8, 11)):
    e.line(m, x, m+0.25, y)

# 8, 16 and 24: the two-key pickups open into full-width
# fans with an up at the top. Keep the independent side hits.
for a, b in ((8, 9), (16, 16.625), (24, 24.625)):
    e.guide_up(a, 7, b)
# 16 and 17.25: the side traces lift clear of the next arm.
for m, x in ((16, 11), (17.25, 0)):
    e.kind(m, x, 'CHR')
    e.air(m, x)
# 17.25-23.875: one gold guide at a time. The hand on
# each arc rises as the other comes down. Follow the tight
# turns on the left as well as the broad curves to the right.
for m in (17.25, 21.25):
    e.guide_up(m, 11, m+.375)
    e.guide_up(m+.625, 5, m+1.375)
    e.guide_up(m+1.375, 0, m+1.75)
    e.guide_up(m+2.375, 0, m+2.625)
e.guide_up(19.875, 11, 20.625)
save(e, 564, 26)
