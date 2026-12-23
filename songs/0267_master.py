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
save(e, 267, 28)
