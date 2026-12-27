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

# 7: hold both flicks up to the next chord.
e.line(7.5, 0, 8, 0)
e.line(7.5, 12, 8, 12)
# 9-15: alternate the flicks, starting on the left. Leave the offbeats
# to the opposite hand.
for m, x, y in ((9.4375, 0, 0), (11.4375, 12, 12), (13.4375, 0, 0), (15.4375, 12, 11)):
    e.line(m, x, m+0.3125, y)
# 19: hold both flicks up to the next chord.
e.line(19.875, 0, 20.125, 0)
e.line(19.875, 12, 20.125, 12)
# 47 and 51: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((47.875, 0), (51.875, 8)):
    e.line(m, x, m+0.125, x)
# 60 and 62: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((60.8125, 0, 0), (62.8125, 8, 12)):
    e.line(m, x, m+0.1875, y)
save(e, 69, 28)
