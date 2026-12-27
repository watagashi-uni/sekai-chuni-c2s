"""てらてら MASTER"""
from song import *

e = start()
# m5: keep the three loops formed by the two slides.
# m38.625 and 66.375: the passing slide brushes a real tap.
# Use the protected attacks and leave each slide at full width.
# m73-74: the chord between the two pairs is a new strike.

# 1 and 64: hold both flicks through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((1, 0, None), (1, 8, 13), (64.375, 4, 3), (64.375, 8, None)):
    e.line(m, x, m+0.25, y)
# 9-13 and 96-100: bring each raised hand back on its next hit after
# the gap.
for m, x, y in ((9, 8, 12), (13, 0, 0), (96.5, 0, 0), (100.5, 8, 12)):
    e.line(m, x, m+0.25, y)
# 57 and 95: alternate the slide releases over the rests, starting on
# the right.
for m, x, y in ((57.5, 12, 8), (95.5, 0, 5)):
    e.line(m, x, m+0.25, y)
# 59: keep both hands up from the lifts to the next pair of hits.
e.line(59.875, 4, 60.125, 0)
e.line(59.875, 8, 60.125, 7)
# 60: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(60.375, 12, 60.625, 12)
save(e, 257, 30)
