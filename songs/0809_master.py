"""敗走 MASTER"""
from song import *
e = start()
e.flow()

# m13: both trace heads continue the holds. Each hand
# follows its own curve until its original release.
for x in (0, 11):
    h, arm = e.long(13.5, x), e.long(13.75, x)
    h.kind = 'SLD'
    h.points += arm.points[1:]
    h.air = arm.air
    e.c.longs.remove(arm)

# m4.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(4.75, 3, 'CHR')
e.line(4.75, 3, 4.875)
e.kind(6.25, 11, 'CHR')
e.line(6.25, 11, 6.375, 11)
e.kind(6.75, 8, 'CHR')
e.line(6.75, 8, 6.875)
e.kind(7.75, 3, 'CHR')
e.line(7.75, 3, 7.875)

# m20.375: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(20.375, 9).ex = True

# 9, 10 and 12: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((9.75, 8, 9), (10.25, 11, 9), (10.75, 8, 9), (12.75, 11, 8)):
    e.line(m, x, m+0.125, y)
# 11: keep the left hand up from the flick to the next hold while the
# right follows the long note.
e.line(11.75, 3, 11.875, 0)
# 20: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(20, 0, 20.125, 0)
# 26: alternate the flicks, starting on the left. Leave the ground
# notes to the opposite hand.
for m, x in ((26.25, 0), (26.75, 11)):
    e.line(m, x, m+0.25, x)
# 27: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(27.75, 8, 27.875, 12)
# 30: open out from the paired lifts to the next chord.
e.line(30, 0, 30.125, 0)
e.line(30, 8, 30.125, 12)
# 32: keep the left hand up from the slide release to the next hold
# while the right follows the long note.
e.line(32, 0, 32.125, 1)

# 14-17: the same two-tick swipes start from taps as well as
# slide tips. Preserve the side changes and the next fresh heads.
for m in (14.75, 15.25, 15.75, 16.75, 17.25, 17.75):
    e.add('FLK', m + 1/192, 3 if m < 16 else 9, 4, flick='L' if m < 16 else 'R')
# 19 and 22-23: one stroke to the wall, then two back in.
for m, x, way in ((19.75, 12, 'R'), (22.75, 4, 'R'), (23.25, 8, 'L')):
    e.add('FLK', m + 1/192, x, 4, flick=way)
save(e, 809, 27)
