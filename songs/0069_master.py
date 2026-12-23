"""フラジール MASTER"""
from song import *
e = start()
# The draft thins out lifts an eighth (0.236 s) apart on one side.
# 23: the last of the four curves on the right leaves the floor like
# the three before it.
e.long(23.75, 13, end=True).air = 'AUR'

# 39 and 43: three side flicks by the outer hand; the other one plays
# the taps between them.
e.air(39.75, 10, 'AUR')
e.air(43.75, 5, 'AUL')

# 47 and 51: three wide ups wander over the field. The hands take the
# taps between them in turn.
e.air(47.625, 12)
e.air(51.75, 8)

# 49 and 53: the short hold ends in an up beside the other hand's.
for m, x in ((49.3125, 1), (53.3125, 13)):
    e.long(m, x, end=True).air = 'AIR'

# 54: three side flicks to the left and three to the right, each hand
# on its own edge while the other one taps along.
for m, x, way in ((54, 2, 'AUL'), (54.125, 2, 'AUL'), (54.375, 12, 'AUR'), (54.5, 12, 'AUR')):
    e.air(m, x, way)

# 31: both hands go up together twice, with nothing else on the beat
# after, and come down on the next pair.
for x in (1, 8): e.kind(31, x, 'CHR')
for m, x, y in ((31, 1, 6), (31, 8, 13), (31.625, 1, 1), (31.625, 8, 13)):
    e.line(m, x, m+.25, y)
save(e, 69, 28)
