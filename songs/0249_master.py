"""ぼくらの16bit戦争 MASTER"""
from song import *
e = start()
# 4.1875 and 7.1875: both hands flick the same way twice in 246 ms.
# Keep both chords and lift on the broad second one in each pair.
e.air(4.1875, 7, '')

# 5.6875-5.9375 and 8.6875-9.0625: chords shift left and right.
# Lift the outside hand each time while the other strikes the middle.
# Each hand then has 492 ms between lifts, including on the final pair.
for m in (5.8125, 8.6875, 8.9375):
    e.air(m, 8, '')
    e.air(m, 13, 'AUR')
for m in (5.9375, 9.0625):
    e.air(m, 8, '')

# 32.5625: keep every crossing of the two rapidly swapping slides.
# 43.5: the right hand can cover both neighbouring ends. Start the
# four lifts on the left and alternate to reach the one at 44.
e.air(43.875, 1)

# 61-63: keep the short holds between taps separate. At 72.9375
# one hand keeps hitting the middle while the other takes the growing
# strokes. Lift on the last, as in the medley.

# 3 and 5: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((3.5625, 4, 0), (5.0625, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 17: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(17.0625, 0, 17.3125, 5)
# 44 and 51: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((44, 4, 0), (51.3125, 12, 8)):
    e.line(m, x, m+0.125, y)
# 63: keep the right hand up from the slide release to the next tap
# while the left takes the two taps.
e.line(63.3125, 11, 63.5625, 8)
# 66: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(66.625, 0, 11, 66.875, 0)
save(e, 249, 34)
