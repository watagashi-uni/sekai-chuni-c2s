"""乙女解剖 MASTER"""
from song import *
e = start()
# 19.75 and 27.75: a pair flicked outwards closes the phrase, with
# a beat of rest before the same alternating figure starts again.
# Both hands stay up until its first two keys.
for m, a, b, right in ((19.75, 5, 10, 13), (27.75, 5, 10, 12)):
    for x, y in ((a, 2), (b, right)):
        e.kind(m, x, 'CHR')
        e.line(m, x, m + .25, y)

# 20: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((20, 0, 4), (20.25, 12, 8), (20.5, 0, 4), (20.75, 12, 8)):
    e.line(m, x, m+1/6, y)
# 28: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((28, 8, 8), (28.25, 0, 4), (28.5, 8, 8), (28.75, 0, 4)):
    e.line(m, x, m+1/6, y)
# 29: sustain the central flick over the rest and land on the tap.
e.line(29.875, 5, 30.125, 5)
# 46: carry both flicks to the right in parallel across the rest.
e.line(46.4375, 0, 46.625, 5)
e.line(46.4375, 8, 46.625, 12)
save(e, 92, 28)
