"""Iなんです MASTER"""
from song import *
e = start()
# m17.625. Keep both separate shaking strips, including the
# shorter one on the right and the longer one on the left.

# m26-27. Even at half tempo these three 24th pickups repeat
# into chords after 108 ms. Split between fingers, moving
# the pickup one key inward so both hits have two keys.
for m, key, a, b in ((26+20/24, 14, 12, 14),
                     (26+23/24, 1, 2, 0),
                     (27+2/24, 9, 7, 9)):
    e.place(m, key, a, 2)
    e.place(m+1/24, key, b, 2)

# m41. The I is one hit with a narrow stem and two bars.
# Keep the letter separate from the pair of crossing arcs.

# 10 and 14: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((10, 0, 0), (14, 8, 12)):
    e.line(m, x, m+0.25, y)
# 29: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((29, 0, 4), (29.375, 12, 8)):
    e.line(m, x, m+0.125, y)
# 31: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(31.375, 0, 31.625, 5)
e.line(31.375, 12, 31.625)
save(e, 304, 31)
