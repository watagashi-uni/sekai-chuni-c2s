"""QUEEN MASTER"""
from song import *
e = start()
# 12, 16 and their reprises: each guide is one straight
# stroke out and back. Use constant widths and a visible
# corner at the exact reversal, including the wider coda.
for m, a, b, w in ((12, 0, 5, 4), (16, 12, 7, 4), (52, 0, 5, 4),
                    (56, 12, 7, 4), (94, 0, 5, 5), (98, 11, 5, 5)):
    e.drop(m+.25, a)
    e.slide((m+.25, a, w), (m+.375, b, w), (m+.5, a, w))

# 16: keep the middle hand up through the two-bar rest.
e.line(16.5, 4, 18.5, 0)

# 32: lift both hands from the crossing and again on the
# accented pair, staying up through the second gap.
for x in (1, 9):
    e.long(32, x, end=True).air = 'AIR'
e.long(32.5, 0).ex = True
e.line(32.125, 0, 32.5, 0)
e.line(32.125, 8, 32.5, 5)

# 47 and 89: the right hand repeats its up while the left
# plays the gold steps. Hold the following left up at 48.
for m in (47.625, 89.625):
    e.air(m, 11)
e.line(48, 0, 48.5, 0)

# 4, 5, 29, 37 and 38: keep both hands up from the lifts to the next
# pair of hits.
for m, x, y in ((4.75, 4, 5), (4.75, 8, 11), (5.75, 0, 0), (5.75, 12, 7), (29.875, 3, 5),
                (29.875, 8, 12), (37.25, 3, 4), (37.25, 8, 8), (38.25, 0, 5), (38.25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 18: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(18.875, 12, 19.125, 12)
# 52, 94 and 95: sustain the flicks over the long notes on the other
# side. Land on the next slide for that hand.
for m, x in ((52.75, 0), (94.75, 0), (95.25, 12)):
    e.line(m, x, m+0.25, x)
save(e, 506, 29)
