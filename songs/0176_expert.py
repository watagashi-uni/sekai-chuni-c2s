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

guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 176, level=32)
