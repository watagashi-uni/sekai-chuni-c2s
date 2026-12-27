"""Bad ∞ End ∞ Night MASTER"""
from song import *
e = start()
# 34-46 and 67-88: the short curves share lanes with the
# returning hit, but the opposite hand plays between them.
# Keep the 98 ms gap and guard each new attack.
for m, x in ((34.75, 5), (38.75, 7), (46.75, 0), (76.25, 7),
             (87.75, 5), (88.25, 5)):
    e.long(m, x).ex = True
for m, x in ((35, 0), (39, 12), (67.75, 7), (68.25, 5),
             (75.75, 5), (88.5, 0)):
    e.kind(m, x, 'CHR')

# 51-52: the broad accent opens two parallel sweeps. Only
# the outside hand rises at each turn and returns to that edge.
e.kind(51, 0, 'CHR')
e.line(51, 0, 51.25, 7)
e.long(52, 0).ex = True
e.line(51.75, 0, 52, 0)
e.line(52.25, 12, 52.5, 11)
e.line(61, 0, 61.25, 8)

# 69-71: the free hand alternates inward and outward over the
# partner's curve. At 76 keep the middle of the four fast ups.
for m, x, y in ((69.5, 5, 0), (70, 5, 12), (70.5, 0, 5), (71, 11, 7)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
e.air(76+2/3, 5)

# 31, 63, 90 and 91: hold both lifts up to the next chord.
for m, x, y in ((31, 0, 0), (31, 11, 11), (63, 0, 0), (63, 11, 11), (90, 0, 0), (90, 8, 11),
                (91, 0, 0), (91, 8, 12)):
    e.line(m, x, m+0.25, y)
# 58: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(58, 11, 58+5/12, 11)
# 87: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(87, 0, 87.25, 0)
save(e, 278, 29)
