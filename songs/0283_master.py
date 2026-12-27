"""レイニースノードロップ MASTER"""
from song import *

e = start()
# m62/102: keep the two strips meeting at the middle, then
# lifting outside. m110.125: the right hand needs the centre
# up 156 ms later as the left takes the outside swipe.
# m112.875: keep the closing left strip and the whole zigzag.

# 8, 12 and 14: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((8.875, 0, 5), (8.875, 8, 12), (12.875, 0, 0), (12.875, 12, 7), (14.875, 0, 0),
                (14.875, 12, 7)):
    e.line(m, x, m+0.25, y)
# 27, 29 and 109: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((27, 0, 0), (29.875, 11, 12), (109.125, 12, 12)):
    e.line(m, x, m+0.25, y)
# 31: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((31, 11, 8), (31.375, 0, 4)):
    e.line(m, x, m+0.25, y)
# 40 and 41: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((40.75, 0, 0), (41.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 61, 66 and 68: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((61.875, 0, 0), (61.875, 8, 11), (66.875, 0, 5), (66.875, 12, 12), (68.875, 0, 5),
                (68.875, 12, 12)):
    e.line(m, x, m+0.25, y)
# 83: bring both hands in from the outer flicks to the narrower chord.
e.line(83, 0, 83.25, 4)
e.line(83, 12, 83.25, 8)
# 104 and 107: carry the right-hand releases to the next taps while the
# left hand takes the long notes.
for m in (104.375, 107):
    e.line(m, 12, m+0.25, 12)
save(e, 283, 30)
