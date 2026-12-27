"""ブループラネット MASTER"""
from song import *

e = start()
# m18.875: the left arc has a separate head. Keep the opposite
# taps and the change of hands at m19.875.
# m39 and 73: three outward flicks move towards the middle
# while the other hand taps on the outside. Adjacent lifts on
# this hand are 242 ms apart. Keep the first and third.
for m, x, way in ((39, 11, 'AUR'), (73, 4, 'AUL')):
    e.air(m, x, way)
    e.air(m + 3/16, 8, '')
# m77: the gold centre flicks alternate L-R-L. Each hand can
# come down on its own outer tap before the next lift.
e.air(77, 7, 'AUL')
e.air(77.1875, 9, 'AUR')
# m60-62 and 82.25-83.75: preserve the changing widths and
# the original rapid jumps through the staircase.

# 22: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(22.75, 12, 23, 11)
# 24: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(24.75, 3, 25, 0)
# 28 and 62: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((28.75, 0), (62.75, 12)):
    e.line(m, x, m+0.25, x)
# 38, 40 and 41: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((38, 11, 8), (38.5, 0, 3), (40.75, 3, 4), (41, 8, 8), (41.25, 4, 4), (41.5, 8, 8)):
    e.line(m, x, m+0.25, y)
# 59, 92 and 94: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((59.5, 8), (92.375, 0), (94.375, 11)):
    e.line(m, x, m+0.375, x)
# 74, 75 and 79: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((74.75, 9, 8), (75, 4, 3), (75.25, 8, 8), (75.5, 4, 3), (79.75, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 357, 30)
