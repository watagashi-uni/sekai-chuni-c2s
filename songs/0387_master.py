"""Hello Builder MASTER"""
from song import *
e = start()
# 2 and 4: one arm stays up over the partner's narrowing
# shape, then comes back to the first narrow tap.
for m, x, y in ((2, 11, 11), (4, 0, 3)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 19: land from the last paired hold and tap. The broad ups
# at 21, 47 and 49 hang upright into the next double strike.
e.long(19.25, 5).ex = True
e.line(19, 0, 19.25, 5)
e.line(19, 5, 19.25, 12)
# 21: carry the full-width lift onto the inner hit as at
# 47 and 49. Leave the outer finger free for the new curve.
e.line(21, 0, 21.25, 5)
for m in (47, 49): e.line(m, 0, m+.25)

# 52-55: keep the original two crossing strips and their
# tremolo. Raise both at the fan, then land left first.
e.line(54.75, 0, 55, 0)
e.line(54.75, 8, 55+1/12, 11)

# 20: keep both hands up from the slide releases to the next pair of
# hits.
e.line(20, 0, 20.5, 0)
e.line(20, 9, 20.5, 8)
# 31-36: sustain the slide releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((31+2/3, 0, 0), (32.25, 0, 0), (35+2/3, 8, 11), (36.25, 11, 11)):
    e.line(m, x, m+1/6, y)
# 36 and 43: open out from the paired slide releases to the next chord.
for m in (36.75, 43):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 8, m+0.25, 13)
# 41: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(41, 11, 41+1/6, 11)
save(e, 387, 29)
