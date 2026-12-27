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

# 63: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(63, 8, 63.1875, 8)
# 63, 64 and 65: carry the centre flicks across the gaps to the next
# taps.
for m in (63.25, 64.25, 65.25):
    e.line(m, 4, m+0.1875, 4)
# 67, 68 and 69: carry the centre flicks across the gaps to the next
# taps.
for m in (67.25, 68.25, 69.25):
    e.line(m, 0, m+0.1875, 4)
save(e, 201, 29)
