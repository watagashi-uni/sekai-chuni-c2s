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
# 70: return to the first right tap of the trill after two seconds
# aloft. The left takes the second one.
e.line(70, 0, 71.5, 8)
e.line(72, 0, 72.25, 0)
e.line(72, 12, 72.25, 8)

# 16 and 72: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((16.25, 12, 8), (72.25, 0, 4)):
    e.line(m, x, m+0.5, y)
# 17 and 73: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((17.25, 12, 8), (73.25, 0, 4)):
    e.line(m, x, m+0.375, y)
# 20 and 29-36: carry the right-hand flicks to the next hits while the
# left hand takes the long notes.
for m in (20, 29.75, 32.75, 34.75, 36):
    e.line(m, 12, m+0.25, 12)
# 31: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(31.25, 0, 31.625, 0)
# 33: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(33.25, 0, 33.5, 0)
save(e, 407, 29)
