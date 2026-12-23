"""太陽系デスコ MASTER"""
from song import *
e = start()
# 66.75 and 79.75: the draft took out a lift because the next one is
# 0.2 s later. Both hands have one key each at a time here.
e.air(66.75, 2, 'AUL')
e.long(79.75, 8, end=True).air = 'AIR'

# 1 and 81: one hand is flicked up as the other one starts on a strip
# that takes a whole bar. It stays up until its next key.
e.line(1, 12, 2, 12)
e.line(81, 2, 81.75, 2)
# 29 and 30: an accent flicked to the side and then nothing for more
# than half a bar, first left, then right. That hand waits in the air.
for m, x in ((29, 2), (30, 13)):
    e.line(m, x, m+.625, x)
# Come down on the narrower key itself.
for m, cell, w in ((29.625, 0, 5), (30.625, 11, 5), (81.75, 0, 5)):
    l = next(l for l in e.c.lines if l.points[-1][0] == e.t(m))
    l.points[-1] = (e.t(m), cell, w, *l.points[-1][3:])
save(e, 360, 28)
