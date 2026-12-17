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
save(e, 304, 31)
