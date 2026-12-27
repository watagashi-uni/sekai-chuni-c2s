"""天秤、指先で触れて MASTER"""
from song import *
e = start()
# m42: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m78: keep the left on the zigzag and the right on its exit.
e.follow(78, 4)

# m1: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(1, 1, 1.25, 0)
e.line(1, 9, 1.25)
e.line(33.5, 0, 33.75, 4)
e.line(33.5, 8, 33.75, 8)
e.line(37, 4, 37.25, 1)
e.line(37, 8, 37.25, 11)
e.line(46, 0, 46.25, 0)
e.line(46, 12, 46.25, 12)

# m44/77: stay on the oscillating guide while the free
# hand plays the other side. Strike the centre again at m78.
e.follow(44, 0)
e.follow(77, 5)

# 5 and 9: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((5.5, 11, 8), (9.5, 0, 4)):
    e.line(m, x, m+0.375, y)
# 30, 35 and 40: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x in ((30, 11), (35, 12), (40.5, 0)):
    e.line(m, x, m+0.25, x)
# 34-41: sustain the slide releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((34, 0, 0), (38.5, 0, 4), (39.5, 11, 11), (41, 11, 8)):
    e.line(m, x, m+0.25, y)
# 56: alternate the slide releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((56, 12), (56.5, 0)):
    e.line(m, x, m+0.25, x)
# 68 and 69: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((68, 12), (68.5, 0), (69.5, 12)):
    e.line(m, x, m+0.25, x)
# 74 and 76: sustain the flicks over the long notes on the other side.
# Land on the next hit for that hand.
for m, x, y in ((74, 0, 4), (74.5, 11, 8), (76, 9, 11)):
    e.line(m, x, m+0.25, y)

# 21.875: enter the right strip from the two-key tap on its inside,
# leaving the shaking left path intact.
e.lead_in(21.875, 11, 6, 13)
save(e, 789, 28)
