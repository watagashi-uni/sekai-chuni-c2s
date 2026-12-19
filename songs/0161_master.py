"""magic number MASTER"""
from song import *
from draft import glide_points

e = start()
# m13.5: carry the two short diagonals into the curl, taking
# the pick-ups as relays. Stop smoothing at the first reversal.
e.drop(13.5, 12)
e.drop(13.625, 10)
curl = e.long(13.75, 8)
curl.points[:1] = glide_points([(e.t(13.5), 12), (e.t(13.625), 9),
                               (curl.tick, 7)], 4, set())

# m29/37: one hand travels the field in three strokes. Match
# the two pick-ups with steps on the new edge. The taps on the
# other side keep their lanes. Mirror the same shape at m37.
for m, (a, b, c, d) in ((29, (0, 4, 9, 12)), (37, (12, 8, 3, 0))):
    for i, x in enumerate((a, b, c)):
        e.drop(m + 3*i/16, x + 2)
    e.glide(4, (m, a), (m + 3/16, b), (m + 6/16, c), (m + .5, d))

# m39: continue through both centre steps without reattacking.
save(e, 161, 30)
