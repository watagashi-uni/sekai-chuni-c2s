"""劣等上等 MASTER"""
from song import *

e = start()
# m4.25: the right hand lifts off the centre tap while the left
# travels in from the edge. The next up is on that left tip.
e.air(4.25, 8, 'AIR')
# m29.625-30.375: three arcs with separate neighbouring heads.
# Keep the flickering pair at m52-55 and the short holds at m59.

# 2: carry the right flick straight up to the next tap.
e.line(2.75, 12, 3, 11)
# 52: bring both hands in from the outer slide releases to the narrower
# chord.
e.line(52, 0, 52.25, 3)
e.line(52, 12, 52.25, 9)
save(e, 26, 30)
