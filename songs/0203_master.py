"""トリコロージュ MASTER"""
from song import *
e = start()
# 37.25 to 37.5 and 38.25 to 38.5: three flicks walk outwards, 0.23 s
# apart, while the other hand takes the sixteenths between them.
e.air(37.25, 5, 'AUR')
e.air(37.375, 8, 'AUR')
e.air(38.375, 3, 'AUL')

# 7.875: both strips end in a lift. The left hand takes the shaking strip
# of bar 8; the right one is not needed before the tap that follows it.
e.line(7.875, 12, 8.875, 8)
# 24.625 and 36.5: a double lift closes the phrase. The hands stay up over
# the rest and come down one after the other on the next two taps.
e.line(24.625, 9, 24.8125, 8)
e.line(24.625, 5, 24.875, 0)
e.line(36.5, 5, 36.75, 12)
e.line(36.5, 0, 36.8125, 4)

# 5-6 and 45-46: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((5.4375, 8, 12), (6.4375, 12, 12), (45.4375, 4, 0), (46.4375, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 19: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((19, 8, 8), (19.5, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 57: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(57.375, 13, 57.625, 13)
save(e, 203, 28)
