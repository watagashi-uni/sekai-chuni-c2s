"""ハッピーチートデー MASTER"""
from song import *
e = start()
# m34.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m20.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(20.75, 0, 'CHR')
e.line(20.75, 0, 21)
e.kind(20.75, 11, 'CHR')
e.line(20.75, 11, 21, 11)
e.line(21.75, 3, 22, 3)
e.line(21.75, 7, 22, 5)
e.line(22.75, 7, 23, 4)
e.line(22.75, 9, 23, 8)
e.line(23.75, 5, 24, 5)
e.line(23.75, 8, 24, 8)

# 13 and 31: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((13, 4, 0), (31, 12, 11)):
    e.line(m, x, m+0.25, y)
# 13-14 and 25-26: sustain the slide releases over the long notes on
# the other side. Land on the next tap for that hand.
for m, x, y in ((13.5, 8, 13), (14, 4, 0), (14.5, 8, 13), (25.75, 12, 12), (26.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 27: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(27.75, 12, 28, 12)
# 33-36: sustain the slide releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((33.25, 0), (34.25, 0), (35.25, 12), (36.25, 12)):
    e.line(m, x, m+1/6, x)
save(e, 463, 26)
