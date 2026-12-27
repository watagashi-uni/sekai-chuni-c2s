"""88☆彡 MASTER"""
from song import *
e = start()
# 13 and 43: protect taps 86 ms after the right-moving tip.
e.kind(13.1875, 9, 'CHR')
e.kind(43.0625, 7, 'CHR')

# 39 and 80: keep every real attack in the rightward stair.
# Hands can alternate; the last right lift leaves the left on the arc.
for t, x in ((39.5, 1), (39.75, 9), (80.375, 1), (80.625, 6), (80.75, 9)):
    e.air(t, x, 'AUR')

# 54: the left returns when the right curve ends. 60 and 64:
# the centre up leads into the next chord on alternating sides.
e.line(54.75, 1, 55.875, 1)
e.kind(60.5, 6, "CHR")
e.kind(64.5, 6, "CHR")
e.line(60.5, 6, 60.875, 1)
e.line(64.5, 6, 65, 13)

# 23: open out from the paired flicks to the next chord.
e.line(23.625, 0, 23.875, 0)
e.line(23.625, 8, 23.875, 12)
# 26-31: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((26, 0, 4), (26.375, 8, 12), (26.75, 0, 4), (27.125, 8, 12), (30, 12, 8),
                (30.375, 4, 0), (30.75, 12, 8), (31.125, 4, 0)):
    e.line(m, x, m+0.25, y)
# 65-71: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((65, 12, 8), (65.75, 0, 4), (67, 0, 4), (67.75, 12, 8), (69, 0, 4), (69.75, 12, 8),
                (71, 12, 8), (71.75, 0, 4)):
    e.line(m, x, m+0.25, y)
save(e, 224, 29)
