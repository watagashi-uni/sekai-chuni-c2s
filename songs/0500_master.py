"""余花にみとれて MASTER"""
from song import *
e = start()
e.flow()

# m12.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(12.75, 3, 12.875)
e.line(12.75, 7, 12.875, 7)
e.line(13.75, 7, 13.875, 5)
e.line(13.75, 11, 13.875)
e.line(14.75, 5, 14.875, 3)
e.line(14.75, 8, 14.875)
e.line(15.75, 5, 15.875)
e.line(15.75, 8, 15.875, 9)

# m11: the second arm is a trace on a two-key strip.
# Divide the junction between hands before they fan out.
right, left = e.long(11, 7), e.long(11.375, 7)
right.points = [(t, 8, 2, True) if t == e.t(11.375) else (t, x, w, show)
                for t, x, w, show in right.points]
left.points[0] = (e.t(11.375), 6, 2, True)
left.ex = True

# m2: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(2, 5).ex = True
e.long(3, 5).ex = True
e.long(4, 5).ex = True

# 1, 2 and 3: alternate the slide releases, starting on the right.
# Leave the long notes to the opposite hand.
for m, x, y in ((1.375, 12, 9), (2.375, 0, 4), (3.375, 12, 9)):
    e.line(m, x, m+0.25, y)
# 6: keep the left hand up from the slide release to the next tap while
# the right follows the long note.
e.line(6, 0, 6.125, 5)
# 12: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(12, 11, 12.25, 11)
# 25 and 33: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((25.5, 9, 8), (33.75, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 29 and 34: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m in (29, 34):
    e.line(m, 0, m+0.125, 0)
# 29: carry the right-hand flicks to the next taps while the left hand
# takes the offbeats.
for m, x, y in ((29.1875, 11, 11), (29.75, 11, 8)):
    e.line(m, x, m+0.125, y)
# 29: carry the left slide release inwards to the next tap.
e.line(29.625, 0, 29.75, 3)

# 8-10: the free hand follows three gold pickups and ups.
# Hold still in the middle twice and sweep left in between.
# Keep the other hand on the long undulating strip.
for m, x in ((8.625, 7), (9.625, 11), (10.625, 7)):
    e.guide_up(m, x, m+.125)
save(e, 500, 25)
