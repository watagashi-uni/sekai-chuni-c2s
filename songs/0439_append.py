"""一千光年 APPEND: one long note in the middle from the first bar to the last. A hand
is on it all the time and the other plays the whole song, so nearly every key that
crosses the middle lies on it. All as PJSK has it."""
from song import *
e = start()
# The long one flashes out to either side for a tick at some hits: in c2s thorns on it. It is a HOLD.
last = e.long(.6875, 8).last / 384
e.drop(.6875, 8); e.hold(.6875, last, 7, 3)
# 2.6875-3: a slide with a ragged edge, a notch every 0.04 s: one smooth one over the same keys.
l = e.long(2.6875, 8); l.points = [l.points[0], (e.t(2.96875), 3, 11, False), l.points[-1]]
# 11.125: a swipe to the right along a guide, 0.08 s a trace: the one in the middle is of it too.
e.cut(11.1875, 12); e.add('FLK', 11.1875, 11, 2)
# 14.875, 15.375, 15.875, 16.375: the same swipe four times, each broader than the one before: a flick
# to the right and two more at 0.02 s, along a guide. Over the floor to the side, no lift.
for m, key in ((14.875, 12), (15.375, 8), (15.875, 4), (16.375, 1)): e.air(m, key, '')
save(e, 439, 31)
