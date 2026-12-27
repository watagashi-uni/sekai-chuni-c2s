"""仮死化 MASTER"""
from song import *
e = start()
# 67 and 69: a half-field gold key is flicked outwards while the other
# hand starts a wide strip of two beats. The next key is the same half
# of the field again: straight up, and down on it.
e.line(67, 8, 67.5, 8)
e.line(69, 0, 69.5, 0)
# 81-83: each strip is two beats long and ends in an outward flick on
# the head of the next one. The hands take turns: one on the strip,
# the other in the air until its own next head.
e.line(81, 12, 81.5, 9)
e.line(81.5, 0, 82, 0)
e.line(82, 9, 82.5, 8)
e.line(82.5, 0, 83, 0)

# 4 and 8: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m in (4.5, 8.5):
    e.line(m, 5, m+0.25, 0)
    e.line(m, 8, m+0.25)
# 35-38 and 51-55: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((35.5, 0), (38.5, 12), (51, 12), (55, 0)):
    e.line(m, x, m+0.25, x)
# 46: hold both slide releases up to the next chord.
e.line(46.5, 4, 46.75, 5)
e.line(46.5, 8, 46.75, 12)
save(e, 267, 28)
