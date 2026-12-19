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
save(e, 512, 30)
