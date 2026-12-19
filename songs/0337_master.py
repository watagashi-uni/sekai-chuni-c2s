"""METEOR MASTER"""
from song import *

e = start()
# m29-31: the strips touch at the middle divider, but the
# staircase and the stationary hand exchange sides twice.
# m84.875: keep both pulsing inner edges and both outward lifts.
# m87.4375: the right hand restarts after the sixteenth rest.
# Keep all three left taps around the second head.

# m73: carry the up at the end of the widening slide into
# the first empty bar. Leave the following two bars quiet.
e.line(73, 8, 74)
save(e, 337, 30)
