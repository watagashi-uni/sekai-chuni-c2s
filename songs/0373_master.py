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
save(e, 373, 29)
