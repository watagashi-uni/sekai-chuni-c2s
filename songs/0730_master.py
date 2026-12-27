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

# 68.859375: the narrow trace leads the final right sweep
# into the jump. Start brushing before the two wider dots.
e.flick(68+55/64, 11, 'R')

# 3, 9, 17, 50 and 52: sustain the flicks over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((3.125, 12, 12), (9.75, 0, 4), (17.75, 0, 4), (50.5, 0, 0), (52.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 5 and 6: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x in ((5.75, 12), (6.125, 0)):
    e.line(m, x, m+0.25, x)
# 15, 29, 50 and 52: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((15.75, 0, 4), (29.25, 4, 3), (50.25, 12, 8), (52.25, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 42 and 43: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((42.5, 11, 9), (43.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 57 and 59: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((57, 0, 0), (59, 9, 12)):
    e.line(m, x, m+0.25, y)
# 64 and 66: alternate the hold releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((64.875, 4, 0), (66.875, 9, 13)):
    e.line(m, x, m+0.25, y)

# 2.5625: the two rightward steps end exactly on the four keys of the
# next attack.
e.kind(2.5625, 5, 'CHR')

# 38.5-39.5: keep the wide strip under the inner fingers.
# Pass it across on each side up. Right, left, right return
# to their own taps while the held strip changes width.
for m, x, y in ((38.5, 8, 6), (39, 0, 6), (39.5, 8, 11)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
save(e, 730, 28)
