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

# 27, 54 and 120: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((27, 0, 0), (54, 0, 0), (120, 11, 12)):
    e.line(m, x, m+0.25, y)
# 51, 52 and 53: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((51, 8, 8), (52, 3, 0), (53, 11, 11)):
    e.line(m, x, m+0.375, y)
# 74, 75 and 83: hold both flicks through the rest. Only the side with
# a new hit needs to land.
for m, x, y in ((74, 0, None), (74, 11, 12), (75, 0, 0), (75, 11, None), (83.75, 0, 0),
                (83.75, 12, None)):
    e.line(m, x, m+0.25, y)
# 76: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((76, 0, 3), (76.5, 11, 9)):
    e.line(m, x, m+0.25, y)
# 108-111: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((108, 0, 3), (108.5, 12, 9), (109, 0, 3), (109.5, 11, 8), (110, 0, 4), (110.5, 12, 8),
                (111, 0, 4), (111.5, 11, 7)):
    e.line(m, x, m+0.25, y)
save(e, 162, 32)
