"""初音天地開闢神話 MASTER"""
from song import *
e = start()
# 56.75: the rapid tremor keeps all 25 points. At 85-87 the lifts
# alternate sides over the triplets, leaving the other hand on the taps.
# 117.75 and 133: the narrow climb and the descending trill retain
# distinct keys. At 153.75-157.75 one hand holds the central pulse
# while the other crosses it. Keep both paths and the final long hold.

# 9, 13 and 160: sustain the releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x in ((9.75, 12), (13.75, 0), (160.5, 0)):
    e.line(m, x, m+0.25, x)
# 11 and 15: alternate the flicks over the rests, starting on the
# right.
for m, x in ((11.75, 12), (15.75, 0)):
    e.line(m, x, m+0.25, x)
# 27, 32, 37 and 42: alternate the flicks, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((27.25, 0, 0), (32.25, 12, 12), (37.75, 3, 0), (42.75, 9, 12)):
    e.line(m, x, m+0.25, y)
# 28 and 33: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((28.25, 12), (33.25, 0)):
    e.line(m, x, m+0.25, x)
# 70, 71 and 124: hold both flicks up to the next chord.
for m, x in ((70.75, 0), (70.75, 11), (71.25, 0), (71.25, 11), (124.75, 0), (124.75, 12)):
    e.line(m, x, m+0.25, x)
# 89: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(89.75, 8, 90, 8)
# 143: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((143.25, 0), (143.5, 11)):
    e.line(m, x, m+0.25, x)
save(e, 186, 34)
