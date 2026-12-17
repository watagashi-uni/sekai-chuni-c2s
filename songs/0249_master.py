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
save(e, 249, 34)
