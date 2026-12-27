"""Flyer! APPEND"""
from song import *
e = start()
# 14-15.25, 83-84.25: five slides struck one by one across the field, each swept back towards the first
# side and widened; their ends come 1/384 apart in a fling to the other side. check.py's 3 hands at 15 and
# 84 are two: the four slides already struck all lie over the same few keys there (3.3-8.8 at 15,
# 7.2-12.7 at 84), one palm holds them while the other hand strikes the fifth head. At the ends each
# hand lifts once (draft thin_airs(): the last end of each hand keeps the side AIR).
# 57-58: four slides closing into the middle, ends 1/384 apart: as PJSK draws them.
# 62-62.875: a critical tap with three traces 1/128 apart away from the hold beside it: a quick swipe,
# CHR and FLKs pointing the way it goes (draft).

# 43: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(43.5, 0, 43.75, 4)
# 51 and 67: hold both slide releases up to the next chord.
for m, x, y in ((51.125, 3, 0), (51.125, 11, 8), (67.125, 3, 4), (67.125, 11, 12)):
    e.line(m, x, m+0.25, y)
# 71: carry the left flick inwards to the next tap.
e.line(71.75, 0, 72, 4)
# 72: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(72, 11, 72.375, 9)
save(e, 182, 29)
