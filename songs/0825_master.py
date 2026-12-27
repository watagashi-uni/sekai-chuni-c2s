"""ディスコティックブルー MASTER"""
from song import *
e = start()
e.flow()

# m29-31: lift on each wide tap and leave the right slide free.
for m, w in ((29.25, 11), (29.75, 11), (30.25, 12), (31.25, 16), (31.75, 16)):
    e.cut(m, 2)
    e.place(m, 0, 0, w)
    e.air(m, 0)
# m57: both strips cover the first trace of the contraction.
e.cut(57.375, 5)

# m0: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(0, 1, 0.375, 3)
e.line(0, 9, 0.375)
e.line(34, 0, 34.375, 3)
e.line(34, 13, 34.375)

# m62.4375: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(62.4375, 4).ex = True

# 1-6: alternate the slide releases, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((1.25, 11, 8), (1.75, 0, 4), (2.25, 8, 8), (5.25, 0, 4), (5.75, 9, 8), (6.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 16: keep the right hand up from the slide release to the next tap
# while the left takes the two taps.
e.line(16.125, 8, 16.375, 8)
# 18, 20 and 23: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((18.75, 9, 8), (20.75, 4, 0), (23.25, 1, 3)):
    e.line(m, x, m+0.25, y)
# 21: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(21.25, 12, 21+5/12, 8)
# 21: carry the right flick inwards to the next tap.
e.line(21.75, 12, 22, 8)
# 23 and 24: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((23.75, 1, 0), (24.25, 1, 5)):
    e.line(m, x, m+0.25, y)
# 44: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(44.5, 0, 44.6875, 4)

# 43.5-44 and 47: take the original strike into the bend. Mark the
# trace on each approach and keep the other hand free for its own
# hits.
for m, x, y in ((43.5, 7, 9), (43.6875, 5, 3), (43.875, 5, 8), (47, 4, 9)):
    e.lead_in(m, x, 6, y)
save(e, 825, 28)
