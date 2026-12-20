"""エンドマークに希望と涙を添えて EXPERT"""
from song import *
e = start()
# 41, 86 and 88: the accented hand lifts once a beat at 257 BPM.
# Its partner plays the single taps in between. Keep both lifts at
# 85.75, then take the left swipes with the left hand and mirror it.
for m, k in ((41.25, 4), (41.5, 3), (85.75, 12)): e.air(m, k)
for m, k in ((86.25, 3), (86.5, 0), (86.75, 0)): e.air(m, k, 'AUL')
for m, k in ((88, 5), (88.25, 11), (88.5, 5)): e.air(m, k, 'AUR')
# 65: lift off the shrinking strip, then alternate the two wide
# up flicks. At 100 and 104 the same pattern as 41 runs into a
# curve on the other side. Keep the pickups and all three lifts.
e.long(65, 6, end=True).air = 'AIR'
e.air(65.25, 6)
for m, keys in ((100.5, (1, 4, 6)), (104.5, (13, 10, 8))):
    for i, k in enumerate(keys): e.air(m + i/4, k)
# 77: the left hand stays up over the right-hand slide until its
# matching curve starts. At 98 and 139.25 land on the next accent
# after the rest. Keep the crossing and final tremolo intact.
e.line(77, 1, 77.5, 1)
e.long(77.5, 1).ex = True
e.line(98, 6, 98.5, 8)
e.line(139.25, 4, 140, 1)
e.long(140, 1).ex = True
save(e, 162, 32)
