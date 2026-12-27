"""プシ APPEND"""
from song import *
e = start()
# 9.625, 13.625, 81.6-83.75: notes held that shake every 4 to 8 ticks, up to over half the field: effects,
# kept as PJSK draws them.
# 11.875: a trace on the end of the hold, while the other hand starts the next: the end, not a FLICK
e.cut(11.875, 8)

# 71 and 73: sweep away from the starting half. Keep both
# traces on the same path as the hand passes the middle.
e.flow(71, 71.375)
e.flow(73.25, 73.375)

# 42: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(42.875, 0, 43.125)
e.line(42.875, 8, 43.125, 11)
# 43: sustain the central flick over the rest and land on the slide.
e.line(43.75, 4, 44, 0)
# 49: sustain the central slide release over the rest and land on the
# tap.
e.line(49.75, 0, 50, 1)
# 91: the paired flicks lead to a single wide hit. Keep both hands up
# to that beat.
e.land_pair(91.375, 1, 9, 91.625, 4)

# 42.5: release with the right and answer with the left. At 53.625 and
# 55.625 the paired side flicks fit one hand. The other strikes the far
# edge and lifts on the next chord.
for m, x, way in ((42.5, 0, 'AUR'), (53.625, 3, 'AUL'), (53.625, 7, 'AUL'), (55.625, 5, 'AUR'), (55.625, 9, 'AUR')):
    e.air(m, x, way)
save(e, 782, 35)
