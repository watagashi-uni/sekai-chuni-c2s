"""ひつじがいっぴき MASTER"""
from song import *
e = start()
# 28: the crossed strips end in a double lift. Both hands stay up; the
# left one comes down on the first key of the run, the right one on
# the third, its next key.
e.line(28.375, 4, 28.625, 0)
e.line(28.375, 8, 28.875, 8)
# 44.75: a hold and a strip end together with a flick. Both hands come
# down on the full-width pair that opens the quiet part.
e.line(44.75, 0, 45, 0)
e.line(44.75, 13, 45, 8)
# 83.875: the left hand is flicked up and has nothing until 84.5, where
# the shaking strip starts. The right one holds its strip meanwhile.
e.line(83.875, 5, 84.5, 0)

# 61, 62 and 63: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((61, 8, 8), (61.875, 8, 8), (62.375, 8, 12), (63, 0, 0)):
    e.line(m, x, m+0.25, y)
# 61-64 and 97: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((61.375, 8, 8), (63.375, 0, 4), (64, 8, 8), (97.375, 0, 4)):
    e.line(m, x, m+0.25, y)
# 69 and 73: hold both lifts up to the next chord.
for m, x, y in ((69, 5, 5), (69, 13, 13), (73, 0, 5), (73, 8, 13)):
    e.line(m, x, m+0.25, y)
# 77, 79 and 81: alternate the releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((77.875, 8, 13), (79.875, 5, 0), (81.875, 8, 8)):
    e.line(m, x, m+0.25, y)
# 97 and 98: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m, x, y in ((97, 0, 0), (97.875, 0, 4), (98.375, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 316, 28)
