"""Hello, Worker MASTER"""
from song import *
e = start()
# 62: the two short lifts before the last fill, with a rest up to 63.
# 63.875: the outward pair that ends it. Both hands stay up and come
# down together on the full-width closing strip.
for m, x, end, y in ((62.625, 5, 63, 0), (62.625, 12, 63, 8),
                     (63.875, 0, 64.25, 0), (63.875, 8, 64.25, 8)):
    e.line(m, x, end, y)
# 8 and 16, mirrored: a gold key is flicked up while the other hand
# swings a strip out and back. The free hand waits in the air.
e.line(8.875, 5, 9.25, 0)
e.line(16.875, 7, 17.25, 12)

# 3: bring both hands in from the outer flicks to the narrower chord.
e.line(3.875, 0, 4.125, 4)
e.line(3.875, 12, 4.125, 8)
# 5, 7 and 38: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((5.25, 0, 0), (7.25, 12, 12), (38.375, 8, 12)):
    e.line(m, x, m+0.25, y)
# 5 and 7: alternate the flicks, starting on the left. Leave the ground
# notes to the opposite hand.
for m, x in ((5.75, 0), (7.75, 12)):
    e.line(m, x, m+0.25, x)
# 44 and 46: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((44.875, 0), (46.875, 12)):
    e.line(m, x, m+0.25, x)
# 57 and 59: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((57.5, 0), (59.5, 12)):
    e.line(m, x, m+0.25, x)
save(e, 286, 28)
