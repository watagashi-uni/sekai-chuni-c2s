"""ヘッジホッグ MASTER"""
from song import *
e = start()
# m80: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m20: three taps slide to short holds. The last destination
# is already held by the right hand through the paired lift.
e.drop(20 + 200/384, 8)
e.cut(20.75, 8)
e.long(19.875, 8).air = 'AIR'
for m, x, y, w in ((20, 0, 5, 4), (20.25, 1, 7, 5)):
    e.carry(m, x, (m + 8/384, y, w))

# m58: Keep the first and last paired lifts as the chords widen.
e.air(58, 1, 'AIR')
e.air(58, 12, 'AIR')

# m12.75: carry the lifts across the gap to the next keys.
e.kind(12.75, 4, 'CHR')
e.line(12.75, 4, 13, 0)
e.line(12.75, 8, 13, 12)
e.kind(20.75, 1, 'CHR')
e.line(20.75, 1, 21, 1)
e.line(20.75, 8, 21, 5)
e.line(33.875, 0, 34.125, 0)
e.line(33.875, 9, 34.125, 9)

# m61.2708: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(61 + 104/384, 5).ex = True
e.long(69 + 104/384, 5).ex = True

# 9: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(9, 8, 9.375, 12)
# 25: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(25, 0, 25.375, 0)
# 29 and 62: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m, x, y in ((29.25, 0, 4), (62.25, 0, 3)):
    e.line(m, x, m+0.25, y)
# 34 and 67: carry the left-hand slide releases to the next taps while
# the right hand takes the long notes.
for m in (34.25, 67.25):
    e.line(m, 0, m+0.25, 3)
# 37 and 70: carry the left-hand flicks to the next slides while the
# right hand takes the offbeats.
for m in (37, 70):
    e.line(m, 0, m+0.25, 0)
# 54, 56 and 77: hold both lifts up to the next chord.
for m, x, y in ((54.75, 0, 3), (54.75, 8, 11), (56.75, 3, 1), (56.75, 8, 12), (77, 0, 1), (77, 8, 13)):
    e.line(m, x, m+0.25, y)

# 61 and 69: carry both edge hits into the centre one after another.
# Mirror the hands on the repeat and lift on the original tips.
for m, x, y in ((61, 11, 5), (61.25, 0, 5), (69, 0, 5), (69.25, 11, 5)):
    e.lead_in(m, x, 8, y)
save(e, 710, 28)
