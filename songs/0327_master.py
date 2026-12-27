"""SnowMix♪ MASTER"""
from song import *

e = start()
# m51/59: the sixteenths end on the right/left respectively.
# Start the two full-width ups with the free hand and alternate.
# m83/91: repeat with the original outward directions.
for m, air in ((51, 'AIR'), (59, 'AIR'), (83, 'AUL'), (91, 'AUR')):
    e.air(m + .5, 8, air)
# m81.5: here both beats are doubles, just 162 ms apart.
# Keep the first pair on the ground and lift on the second.

# 1 and 5: alternate the flicks over the rests, starting on the left.
for m, x, y in ((1.125, 0, 5), (5.125, 7, 7)):
    e.line(m, x, m+0.25, y)
# 31: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(31.125, 8, 31.375, 8)
# 50 and 58: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((50.375, 4, 4), (50.375, 8, None), (58.375, 4, None), (58.375, 8, 8)):
    e.line(m, x, m+0.25, y)
# 78: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(78, 8, 78.25, 11)
# 82 and 90: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((82.375, 0, 1), (82.375, 12, None), (90.375, 0, None), (90.375, 12, 12)):
    e.line(m, x, m+0.375, y)
# 84 and 92: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((84.875, 12), (92.875, 0)):
    e.line(m, x, m+0.375, x)
save(e, 327, 30)
