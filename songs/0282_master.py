"""星空オーケストラ MASTER"""
from song import *
e = start()
# 9 and 11: the returning hand strikes again at the tip lane.
e.kind(9.5, 5, 'CHR')
e.kind(11.5, 7, 'CHR')

# 25: the wide hourglass releases into the left chord. The
# outside double ups at 26 and 82 mirror that return.
for x in (0, 12):
    e.line(25, x, 25.25, 0 if x == 0 else 5)
    for m, y in ((26.75, 0), (82.75, 7)):
        e.kind(m, x, 'CHR')
        e.line(m, x, m+.25, y if x == 0 else y+5)

# 42-46: after each paired release open one arm back out
# to the corner while the other stays above its own edge.
for m, x, y in ((42, 5, 12), (43.5, 0, 7), (45, 5, 12), (46.5, 0, 7)):
    e.line(m, x, m+.25, 0)
    e.line(m, y, m+.25, 12)

# 61-64: land on the first tooth, keep the entire shake,
# and sustain the free hand over its last beat.
for x, y in ((5, 0), (12, 8)):
    e.kind(61.5, x, 'CHR')
    e.line(61.5, x, 61.75, y)
e.line(64.5, 0, 64.75, 0)

# 77-78: four short sweeps are answered by a tap and up
# 100 ms later. Take that hand back to the outer panel.
for m, x, y in ((77.25, 7, 12), (77.75, 5, 0), (78.25, 5, 12), (78.75, 5, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
save(e, 282, 29)
