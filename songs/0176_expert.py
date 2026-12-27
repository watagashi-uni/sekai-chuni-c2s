"""マシンガンポエムドール EXPERT"""
from song import *
from draft import guard
e = start()
# 4.5, 4.75, 62.25, 93.75, 101.75, 114.1875 and 118.1875:
# adjacent diagonals have real attacks. This EXPERT predates
# traces. Keep each strip before the trace-joining pass and
# protect the keys brushed by the original curves.
# 14.625 and 112: both flickering strips are held as drawn.

# 31, 52, 87, 92, 94 and 99: the separate tap comes 68 ms after the
# moving tip, with a tap on the opposite hand at release. Keep both
# attacks and guard only the one the sliding finger can brush early.
for m, k in ((31.0625, 5), (52.0625, 5), (87.0625, 8),
             (92.0625, 4), (94.0625, 12), (99.1875, 4)):
    e.kind(m, k, 'CHR')

# 18 and 88: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((18.75, 0, 0), (18.75, 12, 8), (88.125, 0, 0), (88.125, 12, 12), (88.75, 0, 4),
                (88.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 34: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(34.75, 0, 35)
e.line(34.75, 12, 35, 8)
# 38: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(38.375, 0, 38.625, 4)
# 60: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(60.875, 12, 61.25, 8)
# 76: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(76.625, 0, 77, 4)
# 77: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(77.375, 12, 77.875, 8)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 176, level=32)
