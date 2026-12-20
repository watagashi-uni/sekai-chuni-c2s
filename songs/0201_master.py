"""神のまにまに MASTER"""
from song import *
e = start()
# 38: the full up returns on the gold chord.
e.kind(38, 6, 'CHR')
e.line(38, 6, 38.25)
# 63-65 and 67-69: lift over the opposite arc, then take the
# new outside slide with that same hand as its partner releases.
for m, x, y in ((63.75, 10, 13), (64.75, 3, 1),
                (67.75, 2, 1), (68.75, 10, 13)):
    e.kind(m, x, 'CHR')
    e.long(m+.25, y).ex = True
    e.line(m, x, m+.25, y)
save(e, 201, 29)
