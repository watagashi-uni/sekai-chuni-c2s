"""1925 MASTER"""
from song import *
e = start()
# 45 and 49: a gold key at one edge is flicked up, the other hand taps
# the two triplets beside it, and a wide key closes the beat. The
# flicked hand stays up and comes down on that wide key. 46 and 50
# have a flick on every beat, by turns, and keep them short.
for m, x, y in ((45, 12, 12), (45.5, 0, 0), (49, 0, 0), (49.5, 11, 11)):
    e.line(m, x, m+.25, y)
# 58 and 66: the last pair of a build-up is flicked up by both hands,
# with nothing until the next part.
e.line(58.5, 0, 58.75, 5)
e.line(58.5, 12, 58+5/6, 8)
e.line(66.5, 0, 67, 0)
e.line(66.5, 8, 67, 11)

# 5, 78 and 82: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((5, 12, 8), (78, 12, 12), (82, 0, 0)):
    e.line(m, x, m+1/6, y)
# 5 and 21: carry the left-hand slide releases to the next taps while
# the right hand takes the long notes.
for m, x, y in ((5.25, 4, 4), (21, 4, 0)):
    e.line(m, x, m+1/6, y)
# 19: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((19, 0), (19.25, 12), (19.5, 0), (19.75, 12)):
    e.line(m, x, m+1/6, x)
# 27-31 and 67-71: alternate the flicks, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((27.75, 0, 0), (29.75, 12, 12), (31.75, 0, 0), (67.75, 11, 12), (69.75, 0, 0),
                (71.75, 12, 12)):
    e.line(m, x, m+0.25, y)
save(e, 306, 28)
