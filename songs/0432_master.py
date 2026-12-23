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
save(e, 432, 28)
