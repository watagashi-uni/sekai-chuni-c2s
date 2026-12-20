"""初めての恋が終わる時 MASTER"""
from song import *
e = start()
# 1-3: two fast, rightward strokes in the half-speed intro.
# The first flick of the middle group also travels right.
e.note(2+31/32, 5).flick = 'R'
# 4: the last trace overlaps the incoming left slide by two
# panels. Start the contact there and keep the old entry as
# a step rather than rubbing and pressing again 75 ms later.
e.cut(4, 0)
arm = e.long(4+1/32, 1)
arm.points.insert(0, (e.t(4), 0, 3, True))
arm.ex = True

# 15: protect the right tap 83 ms after the taper.
e.kind(15.0625, 11, 'CHR')
# 47: the two curves release together. 56-57: each free hand
# returns to its own side while the other takes the next bend.
e.line(47.75, 0, 48, 0)
e.line(47.75, 12, 48, 5)
for m, x in ((56.25, 12), (56.75, 0), (57.25, 12), (57.75, 0)):
    e.line(m, x, m+.25, x)

# 64 and 70: carry the full-width ups through the two long
# rests. Keep the entire changing-tempo double wave at 76-88.
e.line(64, 0, 64.5)
e.line(70, 0, 71.5)
e.line(72, 0, 72.25, 0)
e.line(72, 12, 72.25, 8)
save(e, 407, 29)
