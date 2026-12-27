"""ストラタでまちあわせ MASTER"""
from song import *
e = start()
# m9: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m28: the full-width up trace releases the short hold.
e.cut(28.625, 8)
e.long(28.5, 8).air = 'AIR'

# m28.625: carry the lifts across the gap to the next keys.
e.line(28.625, 0, 28.828125, 8)

# 1 and 5: sustain the slide releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((1.5, 11, 13), (1.75, 0, 0), (5.5, 0, 0), (5.75, 12, 13)):
    e.line(m, x, m+0.125, y)
# 12 and 16: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((12.75, 0), (16.25, 12)):
    e.line(m, x, m+0.125, x)
# 16: keep the right hand up from the hold release to the next tap
# while the left takes the intervening tap.
e.line(16.75, 8, 16.875, 8)

# 3.36: sweep in from the edge. At 24 and 28 follow the two short
# guides across the expanding strip without an extra head in the
# middle of the sweep.
e.lead_in(3+23/64, 0, 6, 3)
e.lead_in(24, 12, 6, 1, tail=True)
e.lead_in(28, 0, 6, 8, tail=True)
save(e, 738, 27)
