"""Who? MASTER"""
from song import *
e = start()
# m0: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m43.5: the guide ends on a flick. Lift from the strip.
e.long(43.5, 13, end=True).air = 'AIR'
e.long(45.5, 13, end=True).air = 'AIR'
e.long(46.5, 13, end=True).air = 'AIR'
e.long(47.5, 13, end=True).air = 'AIR'

# m43.5: The pairs of outward flicks change sides every half bar.
e.air(43.5, 0, 'AUL')
e.air(44, 9, 'AUR')
e.air(44.5, 0, 'AUL')
e.air(45, 9, 'AUR')
e.air(45.5, 0, 'AUL')
e.air(46, 9, 'AUR')
e.air(46.5, 0, 'AUL')
e.air(47, 9, 'AUR')
e.air(47.5, 0, 'AUL')

# m43.625: carry the lifts across the gap to the next keys.
e.kind(43.625, 0, 'CHR')
e.line(43.625, 0, 44, 3)
e.kind(44.125, 9, 'CHR')
e.line(44.125, 9, 44.5, 9)
e.kind(44.625, 0, 'CHR')
e.line(44.625, 0, 45, 3)
e.kind(45.625, 0, 'CHR')
e.line(45.625, 0, 46, 3)
e.kind(46.125, 9, 'CHR')
e.line(46.125, 9, 46.375, 8)
e.kind(46.625, 0, 'CHR')
e.line(46.625, 0, 47, 3)

# m40/48: a single out-and-back beside the other arm.
for m, x in ((40.125, 0), (48.125, 11)):
    e.kind(m, x, 'CHR')
    e.follow(m, x)

# m28.25: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(28.25, 4).ex = True
e.long(53.25, 4).ex = True

# 59.25: the free hand travels towards the right edge in
# 29 ms. Its first trace belongs to that brush too.
e.flick(59.25, 11, 'R')

# 19 and 21: alternate the flicks over the rests, starting on the left.
for m, x, y in ((19.75, 0, 1), (21.75, 11, 12)):
    e.line(m, x, m+0.25, y)
# 22: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(22.75, 0, 23, 0)
# 26 and 28: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((26.75, 0, None), (26.75, 11, 8), (28.75, 0, 5), (28.75, 8, None)):
    e.line(m, x, m+0.125, y)
# 37-39 and 55-57: alternate the releases over the rests, starting on
# the left.
for m, x, y in ((37.25, 0, 5), (39.25, 12, 8), (55.75, 0, 4), (57.75, 11, 8)):
    e.line(m, x, m+0.125, y)
# 47: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(47.625, 0, 48, 3)

# 58.5: one hand follows the opening and closing guide as
# the other crosses it. Mark all three pulses, then lift on
# the right while the original strip goes on to the left.
e.kind(58.5, 0, 'CHR')
e.carry(58.5, 0, (58.625, 0, 11), (58.75, 0, 16), (58.875, 5, 11), (59, 11, 5), air='AIR')
save(e, 680, 27)
