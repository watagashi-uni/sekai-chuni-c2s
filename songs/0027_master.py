"""Just Be Friends MASTER"""
from song import *
e = start()
# 2: the long shaking strips of the intro open to both sides
# and lift. Nothing else sounds before the verse starts on 3,
# so both hands stay up for the beat and drop on it together.
for x, y in ((0, 0), (9, 12)):
    e.line(2.75, x, 3, y)

# 43 and 51: two parallel curves are thrown right, later left,
# and the same beat of rest follows. Both hands go up and come
# down side by side on the next pair.
for m, x, y in ((43.25, 4, 5), (43.25, 11, 12), (51.25, 0, 0), (51.25, 7, 7)):
    e.line(m, x, m+.25, y)

# 11, 13 and 15: alternate the flicks over the rests, starting on the
# left.
for m, x, y in ((11, 0, 5), (13, 8, 7), (15, 0, 5)):
    e.line(m, x, m+0.375, y)
# 18: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((18, 8, 8), (18.25, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 40 and 41: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((40.875, 0, 4), (41.125, 12, 8), (41.375, 4, 0), (41.625, 8, 12)):
    e.line(m, x, m+0.125, y)
# 41: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(41.875, 0, 42.125, 0)
save(e, 27, 28)
