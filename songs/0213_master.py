"""ヴァンパイア MASTER"""
from song import *

e = start()
# m36: the left teeth reach into the straight right hold.
# Keep the original width of both. At m53.5 the gold taps
# follow the teeth; at m87 each hand starts on its own side.

# m38.5 and 86.5: the paired gold ups close the phrase.
# Hold both for a beat, keeping the second pair farther
# apart as written. The hands return before the next arcs.
for m, right in ((38.5, 7), (86.5, 13)):
    for key in (1, right):
        e.line(m, key, m + .25)

# 27 and 31: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((27, 0, 0), (27.25, 12, 8), (27.5, 0, 0), (27.75, 12, 12), (31, 12, 8), (31.25, 0, 0),
                (31.5, 12, 8), (31.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 33: hold both slide releases up to the next chord.
e.line(33, 0, 33.1875, 5)
e.line(33, 12, 33.1875, 12)
# 44 and 52: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((44.5, 0, 0), (44.5, 8, None), (52.5, 0, None), (52.5, 8, 8)):
    e.line(m, x, m+0.25, y)
save(e, 213, 30)
