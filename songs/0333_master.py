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
save(e, 333, 31)
