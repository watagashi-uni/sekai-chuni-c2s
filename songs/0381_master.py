"""新人類 MASTER"""
from song import *
e = start()
# m64.625. The left up would precede the two-handed lift
# by 208 ms. Leave this attack on the ground.

# m73 and 77. The opening pair has 417 ms from the previous
# lifts. Lift both, keep the following two gold hits down
# and resume on opposite hands. The last single and the
# chords underneath still have all their ground attacks.
e.air(73, 13, 'AUR')
e.air(77, 2, 'AUL')

# m89. The three pairs draw the lettering. Keep all their
# strokes and the 74-point shaking slide that narrows to
# the right edge after the final left swipe.

# 7, 34 and 74: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((7.5, 12, 12), (34.5, 0, 4), (74.5, 0, 5)):
    e.line(m, x, m+0.1875, y)
# 20, 50 and 52: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((20, 11, 8), (50, 11, 8), (52, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 20, 68, 78 and 87: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((20.25, 0, 4), (68.25, 11, 8), (78.25, 11, 7), (87.25, 0, 3)):
    e.line(m, x, m+0.1875, y)
# 25: hold both lifts up to the next chord.
e.line(25, 0, 25.25, 0)
e.line(25, 13, 25.25, 8)
# 32 and 68: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((32.25, 11, 7), (68, 0, 0)):
    e.line(m, x, m+0.25, y)
# 65-77: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x in ((65.625, 11), (69.625, 0), (73.5, 0), (77.5, 8)):
    e.line(m, x, m+0.25, x)
save(e, 381, 31)
