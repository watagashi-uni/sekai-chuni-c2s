"""HERO MASTER"""
from song import *
e = start()
# m29. The letters of HERO are the played strips. Keep the
# short strokes separate, including the gold crossbar of E.

# m44.25. The first arc ends exactly on the hidden jump of
# the second. A shared point connects the continuing arc to
# the wrong head on readback. Finish the two-tick jump on
# the beat so the right path releases and the left continues.
# The new head at 43.75 really overlaps the moving strip.
# m45, 47, 78 and 80. The pulsing edge also jumps clear of
# each gold flick on the beat. Preserve every preceding step.
for m, k, end in ((43.75, 5, 44.25), (45.25, 1, 45.5),
                  (47.25, 13, 47.5), (78.25, 12, 78.5), (80.25, 2, 80.5)):
    l = e.long(m, k)
    i = next(i for i, p in enumerate(l.points) if p[0] == e.t(end))
    l.points[i:i+2] = [(t-2, x, w, v) for t, x, w, v in l.points[i:i+2]]

# m50.25. The growing gold hits are separate accents over
# the centre strip. Leave it wide under the other hand.
save(e, 414, 31)
