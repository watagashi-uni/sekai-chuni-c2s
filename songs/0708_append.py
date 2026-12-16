"""幽玄ノ乱 APPEND"""
from song import *
e = start()
# The stairs of 2-lane keys at 0.05 s a step (12.5-19.5, 33.5, 35.5, 37.75, 89.5, 110, 141) stay as
# narrow and as far apart as PJSK has them.
# 50: a tap that opens into two lines: their heads are the tap
e.cut(50, 8)
# 56: five long notes lift together, each with its AIR: the trace laid over all of them is that end
e.cut(56, 8)
# 98.375: a critical tap with a hold going on from it, the same keys: the head of the hold
n = e.note(98.375, 8); l = e.long(98.375, 8)
e.c.notes.remove(n); l.points = [(t, n.cell, n.width, True) for t, *_ in l.points]; l.ex = True
save(e, 708, 36)
