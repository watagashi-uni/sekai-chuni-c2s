"""ドリーム・キス MASTER"""
from song import *
e = start()
# 0.46-0.5: the scroll stands still for 0.94 s in front of a
# full-width pane that is cracked down the middle, then runs it
# off at 8 times the speed. Two critical slides with no head and
# no end make it: nothing to press. Draw the pane and its crack,
# one corner a tick, at PJSK's own ticks.
crack = (8, 10, 12.667, 3.333, 11.333, 6, 10, 7.333, 3.333, 10, 4.667, 10, 3.333, 12.667, 3.333, 8)
a, b = 177/384, 192/384
e.draw((a, 0), (b, 0), (b, 16), (a, 16), (a, 0), color='YEL')
e.draw(*((a+i/384, x) for i, x in enumerate(crack)), color='YEL')

# 12 and 36: the last lifts of each descending run have room.
# The other hand takes the notes in between and the raised one
# comes down on its own next key.
for m, x, m2, y in ((12.625, 8, 12.875, 12), (12.875, 0, 13.125, 3), (36.75, 0, 36.9375, 3)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m2, y)

# 1 and 5: bring each raised hand back on its next tap after the gap.
for m, x, y in ((1.25, 3, 0), (1.75, 8, 11), (5.25, 8, 11), (5.75, 3, 0)):
    e.line(m, x, m+0.125, y)
# 32, 36 and 40: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((32.625, 8, 11), (36.5, 0, 0), (36.625, 8, 11), (40.625, 8, 8)):
    e.line(m, x, m+0.125, y)
# 45, 49 and 52: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((45, 8, 12), (49, 0, 4), (52.5, 4, 0), (52.75, 8, 12)):
    e.line(m, x, m+0.125, y)
# 48: alternate the flicks over the rests, starting on the right.
for m, x, y in ((48.5, 12, 8), (48.625, 4, 4), (48.75, 8, 12)):
    e.line(m, x, m+0.125, y)
save(e, 696, 29)
