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

# 10, 21, 52 and 54: alternate the slide releases, starting on the
# right. Leave the long notes to the opposite hand.
for m, x, y in ((10.875, 11, 9), (21.5, 0, 0), (52.375, 11, 11), (54.375, 0, 0)):
    e.line(m, x, m+0.25, y)
# 47: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(47.375, 0, 47.75, 4)
save(e, 439, 31)
