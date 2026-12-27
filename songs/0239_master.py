"""月光 MASTER"""
from song import *
e = start()
# 1-18 and 62: the swung taps come just 92 ms after the moving
# tips. Guard them without cutting off the last turn.
for m, x in ((1.625, 7), (2.625, 5), (5.625, 5), (6.625, 7), (8.375, 7),
             (9, 5), (10.75, 0), (12.375, 5), (13, 7), (14.75, 12),
             (16.625, 0), (18.375, 5), (62.75, 5)):
    e.kind(m, x, 'CHR')

# 8, 12, 25, 30 and 65: same pickup into short notes, with a
# separate opposite-hand hit in the gap. Keep the new attacks.
for m, x in ((8.625, 0), (8.75, 5), (12.625, 12), (12.75, 7),
             (25.625, 0), (30.125, 7), (65.125, 0)):
    e.long(m, x).ex = True

# 19 and 31: sustain the two outward releases to their staggered
# returns. At 66 the full-width release hangs over the last rest.
e.line(19+11/24, 0, 19+17/24, 4)
e.line(19+11/24, 13, 19.75, 8)
e.long(31+11/24, 5).ex = True
e.line(31.25, 12, 31+11/24, 5)
e.line(31.25, 0, 31.5, 0)
# 66.25: follow the broad release down to the left pickup. The next
# hit on the right is just 92 ms later.
e.line(66.25, 8, 66+14/24, 1)
# 35: a three-panel touch on the two-panel hold can catch the
# adjacent right hit early. Keep that tap on its own beat.
e.kind(35.5, 9, "CHR")

# 15: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(15, 12, 15.25, 12)
# 22 and 23: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((22.875, 12), (23, 0)):
    e.line(m, x, m+0.125, x)
# 23: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(23+11/24, 0, 23.625, 0)
# 35: open out from the paired slide releases to the next chord.
e.line(35.25, 4, 35.375, 0)
e.line(35.25, 8, 35.375, 11)
# 57 and 58: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((57.75, 0), (58.125, 12)):
    e.line(m, x, m+0.125, x)
# 58: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(58+11/24, 0, 58.625, 0)
# 65: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(65.625, 0, 12, 65.75, 0)
save(e, 239, 29)
