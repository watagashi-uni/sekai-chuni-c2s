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
save(e, 213, 30)
