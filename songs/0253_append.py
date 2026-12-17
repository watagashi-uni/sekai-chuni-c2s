"""DAYBREAK FRONTLINE APPEND"""
from song import *
e = start()
# 0-4: a slide that swells and narrows every beat, a trace on each swell: an effect, kept as PJSK draws it
# (the traces are its nodes).
# 24: the two long slides held since 19.875 end (PJSK doesn't judge their ends) under a critical trace
# over 4-16 flicked up: both hands lift there. AIR on both ends, not a FLK on top of them.
e.cut(24, 8)
for key in (4, 13): e.long(24, key, end=True).air = 'AIR'
# 29.875: a tap swept left over two traces 1/24 apart: TAP and two FLKs, each its own swipe (draft).
# 34, 38, 50, 54: a slide zigzags across the field every 1/8 while the other keys fall on the side it has
# just left: the hands take the slide in turn on their own side. PJSK's own, kept (hands.py finds it through).
# 48, 56, 60: notes 11-15 keys wide flicked up to alternate sides every 1/8: either hand reaches each,
# so the two take them in turn (draft).
# 58, 62: a slide sweeps across, then three short ones each start back on the side it came from and sweep
# the same way: hand after hand (draft).
# 69.375, 69.875: short slides branch off the long one held through 67.9-71.75 and lift: PJSK's own
# (check.py's note on a long note at 69.875).
# 66.5-67.4, 71-71.75: a slide that shakes and two that swap every 1/16 as they narrow and widen: effects,
# kept as PJSK draws them.
save(e, 253, 30)
