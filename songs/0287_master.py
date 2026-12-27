"""私は、私達は MASTER"""
from song import *
e = start()

# m49.5: carry the lifts across the gap to the next keys.
e.line(49.5, 7, 49.75, 0)

# 17, 19 and 23: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x in ((17, 12), (19, 0), (23, 0)):
    e.line(m, x, m+0.25, x)
# 17-25: sustain the slide releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((17.375, 0, 0), (19.375, 12, 12), (23.75, 11, 12), (24.5, 0, 0), (25.25, 11, 11)):
    e.line(m, x, m+0.25, y)
# 52-57: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x in ((52.75, 12), (53.25, 12), (56.75, 0), (57.25, 0)):
    e.line(m, x, m+0.25, x)
# 53: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(53.75, 12, 54.125, 9)
# 54: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((54.25, 0, 3), (54.75, 12, 9)):
    e.line(m, x, m+0.375, y)
# 55: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(55.25, 0, 55.75, 0)
# 55: carry the right flick straight up to the next tap.
e.line(55.75, 12, 56, 12)
save(e, 287, 27)
