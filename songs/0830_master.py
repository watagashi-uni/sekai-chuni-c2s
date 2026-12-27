"""再会 MASTER"""
from song import *
e = start()
e.flow()

# m67: both traces sit on the shared two-key release.
e.cut(67.5, 7)
e.long(67.5, 7, end=True).air = 'AIR'

# m59.25: The four up flicks alternate hands at 109 ms per hit.
e.air(59.25, 0, 'AIR')
e.air(59.3125, 8, 'AIR')
e.air(59.375, 0, 'AIR')

# m27.5: carry the lifts across the gap to the next keys.
e.line(27.5, 0, 27.75, 0)
e.line(27.5, 8, 27.75, 11)
e.line(29.5, 0, 29.75, 0)
e.line(29.5, 11, 29.75, 11)
e.line(31.5, 0, 31.75, 0)
e.line(31.5, 11, 31.75, 11)

# m48.125: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(48.125, 4, 'CHR')
e.kind(49.9375, 4, 'CHR')

# 11: carry the right slide release straight up to the next tap.
e.line(11.75, 8, 12, 9)
# 12-18: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x, y in ((12.25, 9, 9), (12.75, 11, 9), (13.75, 0, 4), (14.25, 0, 3), (14.75, 0, 3),
                (16.25, 0, 3), (16.75, 9, 11), (18.25, 0, 1)):
    e.line(m, x, m+0.25, y)
# 13, 15, 31 and 50: sustain the flicks over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((13.25, 12, 9), (15.25, 0, 1), (31.875, 3, 0), (50.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 17: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(17.75, 11, 18, 8)
# 18 and 61: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((18.75, 0, None), (18.75, 12, 8), (61.75, 0, None), (61.75, 13, 8)):
    e.line(m, x, m+0.25, y)
# 25: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(25.75, 9, 26, 9)
save(e, 830, 27)
