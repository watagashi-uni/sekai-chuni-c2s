"""エメラルド MASTER"""
from song import *
e = start()
e.flow()

# m46-48: the plain trace sits under the moving hand.
# Only the other hand swipes away from the middle.
for m, x in ((46.5, 8), (47.5, 8), (48.5, 0)):
    e.cut(m, x)
# m55: both inner and outer pairs lift on their own tails.
for m, x in ((55 + 282/384, 3), (55 + 282/384, 9), (55.75, 0), (55.75, 12)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'

# m1.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(1.75, 3, 2, 0)
e.line(1.75, 9, 2, 11)
e.kind(27.75, 0, 'CHR')
e.line(27.75, 0, 28, 1)
e.kind(27.75, 11, 'CHR')
e.line(27.75, 11, 28)
e.kind(32.25, 0, 'CHR')
e.line(32.25, 0, 32.5, 0)
e.kind(32.25, 9, 'CHR')
e.line(32.25, 9, 32.5, 9)
e.line(41.25, 0, 41.5, 0)
e.line(41.25, 8, 41.5, 11)

# m24: the two centre keys are held through both headless
# pieces. Swipe right across them without striking again.
e.cut(24 + 342/384, 7)
e.note(24.875, 3).flick = 'R'
save(e, 730, 28)
