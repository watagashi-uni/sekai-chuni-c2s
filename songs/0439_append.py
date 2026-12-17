"""一千光年 APPEND: one long note in the middle from the first bar to the last. A hand
is on it all the time and the other plays the whole song, so nearly every key that
crosses the middle lies on it. All as PJSK has it."""
from song import *
e = start()
# The long one through the song flashes out to either side for a tick at some hits, and 2.6875-3 has a
# ragged edge: effects, kept as PJSK draws them.
# 11.125: a swipe to the right along a guide, 0.08 s a trace: the one in the middle is of it too.
e.cut(11.1875, 12); e.add('FLK', 11.1875, 11, 2)
# 14.875, 15.375, 15.875, 16.375: the same swipe four times, each broader than the one before: a flick
# to the right and two more at 0.02 s, along a guide. Over the floor to the side, no lift.
for m, key in ((14.875, 12), (15.375, 8), (15.875, 4), (16.375, 1)): e.air(m, key, '')
# 89.875: the right HOLD's left flick and the four traces just
# after it are a single ground swipe while the centre is still held.
# Lift off the last real left flick, after crossing the whole strip.
e.long(89.875, 13, end=True).air = ''
e.swipe(89 + 57/64, 11, 'L')
e.air(89.9375, 1, 'AUL')
save(e, 439, 31)
