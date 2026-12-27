"""初音ミクの激唱 MASTER"""
from song import *
e = start()
# 98-99.25: six full-width flicks frame groups of three taps 75 ms
# apart. Lift on the opening and closing hits. In between, the hands
# have to alternate across the field, so keep the four accents down.
for m in (98.25, 98.5, 98.75, 99): e.air(m, 8, '')
# The O at 25, the X at 27 and 103.25 and the helix at 85.25-86.75
# follow the original paths, as do the shakes at 38, 53 and 122-126.

# m121.25: lift from the last gold accent of the roll. Leave
# the second half of the rest free before the shaking strips.
e.line(121.25, 8, 121.75)

# 33-35 and 67-68: sustain the flicks over the ground notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((33.75, 0, 0), (35.75, 12, 12), (67.75, 9, 7), (68.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 46: keep the left hand up from the hold release to the next slide
# while the right takes the intervening tap.
e.line(46.75, 0, 47, 0)
# 49: hold both flicks up to the next chord.
e.line(49.25, 0, 49.75, 0)
e.line(49.25, 11, 49.75, 12)
# 56, 58 and 62: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((56, 13), (58, 0), (62, 0)):
    e.line(m, x, m+0.5, x)
# 72 and 74: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((72.25, 8, 13), (74.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 86: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(86.75, 0, 87.25)
e.line(86.75, 8, 87.25, 8)
save(e, 131, 35)
