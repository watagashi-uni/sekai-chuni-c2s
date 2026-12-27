"""ヒバナ -Reloaded- MASTER"""
from song import *
e = start()
# 40 and 55: the taps inside the bends are real. Keep the arcs with
# the protected taps on their paths.
# 46-47 and 50-51: one hand lifts at the end of its arc as the other
# starts the next one. Leave the intervening taps and all the lifts.
# 62-68: each one-eighth hold is a fresh attack on the outside.
# 75.875: both final holds run to the same release at 77.5.

# m36.75: the full-width gold up closes the run. Hold it
# in the air for two beats, leaving a beat for the next taps.
e.line(36.75, 7, 37.25)

# 38 and 42: alternate the flicks over the rests, starting on the left.
for m, x, y in ((38.875, 0, 4), (42.875, 12, 9)):
    e.line(m, x, m+0.25, y)
save(e, 6, 33)
