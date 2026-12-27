"""下剋上 MASTER"""
from song import *
e = start()
# 6 and 14: follow each outward release to the next chord.
# 16: keep the right up over the left curve, then lift the left.
e.line(6.5, 0, 6.875, 4)
e.long(14.875, 12).ex = True
e.line(14.5, 13, 14.875, 12)
e.kind(16.5, 12, 'CHR')
e.line(16.5, 12, 17, 5)
e.line(17, 0, 17.25, 7)

# 38, 46, 90 and 98: both hands shift in parallel from the
# two ups, landing on a pair of independent arcs or a short hold.
for m, a, b, x, y in ((38.25, 7, 12, 0, 5), (46.25, 0, 5, 5, 12),
                       (90.25, 7, 12, 0, 5), (98.25, 0, 5, 7, 11)):
    for start_key, landing in ((a, x), (b, y)):
        e.kind(m, start_key, 'CHR')
        e.long(m+.25, landing).ex = True
        e.line(m, start_key, m+.25, landing)

# 48 and 100: guard the free hand's wide flick over the opposite
# expanding curve. Keep the entire speed effect in one strip at 49.
e.kind(48.5, 0, 'CHR')
e.kind(100.5, 12, 'CHR')
# 94: the right hand flicks out before the left takes the wide one.
e.air(94.625, 7, 'AUR')

# 11, 12 and 13: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((11, 0, 3), (12, 12, 9), (13.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 15 and 28: alternate the slide releases over the rests, starting on
# the left.
for m, x, y in ((15, 0, 0), (28, 13, 8)):
    e.line(m, x, m+0.25, y)
# 32 and 84: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((32, 8, 13), (84, 0, 0)):
    e.line(m, x, m+0.5, y)
# 39: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(39.75, 0, 40, 3)
# 59 and 61: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((59, 0, None), (59, 8, 8), (61, 0, 0), (61, 8, None)):
    e.line(m, x, m+0.25, y)
# 102 and 104: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((102.25, 11, 8), (102.75, 0, 0), (104.25, 0, 4), (104.75, 11, 8)):
    e.line(m, x, m+0.25, y)
save(e, 373, 29)
