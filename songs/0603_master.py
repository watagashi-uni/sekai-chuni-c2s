"""ドレミファロンド MASTER"""
from song import *
e = start()
# m1.25: follow the guide on the floor from the non-flick head.
e.ground()

# m3.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(3.75, 0, 'CHR')
e.line(3.75, 0, 4, 0)
e.line(3.75, 11, 4, 11)
e.line(4.75, 0, 5, 0)
e.kind(4.75, 11, 'CHR')
e.line(4.75, 11, 5, 11)
e.kind(5.75, 0, 'CHR')
e.line(5.75, 0, 5 + 11/12)
e.line(5.75, 11, 5 + 11/12, 11)
e.line(10.75, 0, 11, 4)
e.line(10.75, 11, 11, 9)
e.line(12.75, 0, 13)
e.line(12.75, 11, 13, 12)
e.line(14.75, 0, 14 + 11/12)
e.line(14.75, 5, 14 + 11/12)

# 30-32 and 53-59: the broad gold tap leads to a trace head
# in 60 or 90 ms. Slide in from that hit and turn at the
# narrowest point, carrying the original curve and its lift.
for m in (30.5, 31.5, 32.5, 53.5, 53.75, 54.5, 54.75, 55.5,
          57.5, 57.75, 58.5, 58.75, 59.5):
    x = next(n.cell for n in e.c.notes if n.tick == e.t(m) and n.width == 8)
    arm, = (l for l in e.c.longs if e.t(m) < l.tick <= e.t(m+3/64))
    e.clear(m, m+3/64, ('FLK',))
    e.cut(m, x)
    arm.points.insert(0, (e.t(m), x, 8, True))
    arm.ex = True

# 7 and 37: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((7, 0, 5), (7.5, 11, 8), (37.75, 0, 4)):
    e.line(m, x, m+1/6, y)
# 16: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(16.5, 0, 16+2/3)
e.line(16.5, 11, 16+2/3, 8)
# 20: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(20.25, 12, 20.5, 12)
# 42 and 43: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((42.5, 11), (43.5, 0)):
    e.line(m, x, m+0.25, x)
# 47: alternate the flicks over the rests, starting on the right.
for m, x, y in ((47, 11, 11), (47.25, 5, 7), (47.5, 0, 1)):
    e.line(m, x, m+1/6, y)

# 49: both hands trace the figure. Follow the right-hand
# guide through both crossings of the left arc, mark the last
# stationary trace and lift from both edges together.
e.guide_up(49, 11, 49.75, via=(49 + 2/3,))

# 50.75: the travelling critical taps return to the middle.
# The last upward trace gets the single lift of the phrase.
e.kind(50.75, 5, 'CHR')
e.air(50.75, 5)
save(e, 603, 27)
