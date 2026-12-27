"""強風オールバック MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 2.6, 6.6, 34.6, ... "wind": both hands flick outwards twice, an eighth
# (0.22 s) apart. The draft keeps only the second pair. Nothing else is
# played there, so both pairs keep their AIR.
for m, x, y in ((2.625, 1, 13), (6.625, 1, 13), (34.625, 5, 9), (50.625, 1, 13), (58.625, 3, 13)):
    e.air(m, x, 'AUL'); e.air(m, y, 'AUR')
for m, x, y in ((38.625, 5, 10), (54.625, 1, 13), (62.625, 1, 12)):
    e.air(m, x, 'AUL'); e.air(m, y, 'AUR')

# 6.5: the right hand lifts an eighth before that as well.
e.air(6.5, 13)

# 52 and 60: a key over the whole field, a guide as wide and a trace on
# each eighth. Nobody lets go: one long note with a step on each.
e.follow(52, 8)
e.follow(60, 8)

# 49 and 57: the left hand has nothing for the next beats while the
# right one goes on. It stays up.
e.line(49, 2, 50.125, 2)
e.line(57, 2, 57.5, 2)

# 32: carry the paired slide releases over the gap to the two new
# heads.
e.line(32.5, 0, 32.75, 0)
e.line(32.5, 8, 32.75, 8)
# 33 and 63: carry the right-hand flicks to the next taps while the
# left hand takes the long notes.
for m, x, y in ((33.25, 12, 8), (63.25, 11, 11)):
    e.line(m, x, m+0.1875, y)
# 45, 46 and 47: carry the right-hand flicks to the next slides while
# the left hand takes the ground notes.
for m, x, y in ((45.75, 12, 8), (46.25, 12, 9), (47.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 47: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(47.25, 12, 47.5, 8)
# 67-73: alternate the flicks, starting on the left. Leave the offbeats
# to the opposite hand.
for m, x, y in ((67.25, 0, 3), (69.25, 11, 11), (71.25, 0, 3), (73.25, 11, 11)):
    e.line(m, x, m+0.25, y)
# 68, 70 and 72: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((68.25, 0, 3), (70.25, 11, 11), (72.25, 0, 3)):
    e.line(m, x, m+0.25, y)
save(e, 432, 28)
