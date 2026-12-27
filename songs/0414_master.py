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

# 10, 26 and 40: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((10.75, 12, 11), (26.75, 0, 0), (40.5, 11, 11)):
    e.line(m, x, m+0.25, y)
# 21, 23 and 51: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((21.5, 12, 12), (21.875, 12, 11), (23.5, 0, 0), (23.875, 0, 0), (51.75, 11, 13)):
    e.line(m, x, m+0.25, y)
# 35: open out from the paired flicks to the next chord.
e.line(35, 0, 35.25, 0)
e.line(35, 8, 35.25, 12)
# 41, 57 and 74: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x, y in ((41.5, 11, 8), (41.75, 1, 0), (57.5, 1, 3), (74.25, 8, 7), (74.5, 0, 0),
                (74.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 43, 76 and 84: alternate the slide releases, starting on the left.
# Leave the long notes to the opposite hand.
for m, x in ((43.25, 0), (76.5, 11), (84, 0)):
    e.line(m, x, m+0.25, x)
save(e, 414, 31)
