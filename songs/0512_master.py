"""合成するミライ MASTER"""
from song import *

e = start()

# m9/13: the two hands take turns on the floor. The four
# guides start on ordinary taps and turn at the middle trace.
# Keep the edges straight up to each sharp corner.
e.c.lines.clear()
for m, x, y in ((9, 12, 7), (9.5, 5, 0), (13, 0, 5), (13.5, 7, 12)):
    e.cut(m, x)
    e.cut(m + .5, x)
    e.glide(4, (m, x), (m + .25, y), (m + .5, x))

# m47/48: the alternating hand taps inside the broad bend on
# the original beats. Keep both the arc and those four taps.

# m49: lift off the closing funnel through the break.
# m63/65: both hands lift and land together. m66: the left
# stays up until its own first note in the alternating run.
e.line(49.875, 7, 51)
for m, x, end, y in ((63, 0, 63.75, 0), (63, 11, 63.75, 7),
                     (65, 5, 65.75, 5), (65, 12, 65.75, 12),
                     (66.375, 0, 66.8125, 4)):
    e.kind(m, x, 'CHR')
    e.line(m, x, end, y)

# m67: the entire scroll jump is on the expanding slide.
# m71/75/79: the wide traces are already visible relays.

# 14-20: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((14.375, 0, 4), (17.375, 0, 4), (18.125, 0, 4), (19.375, 12, 8), (20.125, 12, 8)):
    e.line(m, x, m+0.25, y)
# 29: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(29.375, 12, 29.625, 8)
# 37: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(37.375, 0, 37.625, 4)
# 51 and 59: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((51, 0, None), (51, 8, 11), (59, 0, 0), (59, 8, None)):
    e.line(m, x, m+0.25, y)
# 72 and 76: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((72.25, 9, 9), (76.25, 1, 3)):
    e.line(m, x, m+0.25, y)
# 85: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(85, 8, 85.25, 8)
save(e, 512, 30)
