"""Mr. Showtime MASTER"""
from song import *
e = start()
# m34.75-36.417. Both sides of the cutout and the lettering
# are played. Keep all the changes of width and both lifts.
# m97.9167. Preserve the two 57-point shakes as separate
# slides. The later full-width hits in m110 are real taps.
# m121.6667. Keep the star and its two centre ups.

# m33.25 and 34.25: both slides lift off on the left, then
# the pair of short holds lift off in the middle. Sustain
# these releases for one beat, leaving the next beat free.
for m, keys in ((33.25, (1, 6)), (34.25, (5, 10))):
    for key in keys:
        e.line(m, key, m + .25)

# 8 and 120: hold both lifts up to the next chord.
for m, x, y in ((8.75, 0, 0), (8.75, 12, 12), (120.25, 5, 0), (120.25, 8, 12)):
    e.line(m, x, m+0.25, y)
# 26, 80 and 99: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((26+5/12, 0, None), (26+5/12, 11, 8), (80.75, 0, None), (80.75, 12, 9),
                (99+11/12, 0, None), (99+11/12, 8, 12)):
    e.line(m, x, m+0.25, y)
# 85, 107 and 108: alternate the flicks, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((85.5, 0), (107+11/12, 11), (108+11/12, 0)):
    e.line(m, x, m+0.25, x)
# 120 and 121: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((120+11/12, 8, 8), (121+1/6, 3, 1), (121+5/12, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 333, 31)
