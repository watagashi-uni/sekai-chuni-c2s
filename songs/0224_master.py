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
save(e, 224, 29)
