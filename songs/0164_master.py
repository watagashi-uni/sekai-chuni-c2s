"""Don't Fight The Music MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides. The slides that swing, zigzag or step with a note on each
# turn (8-9, 36-38, 56, 87-89, 107-109) and the wide ones with a notch where a critical key is struck
# at the edge (45, 49: the hands pass the slide between them) are moves the hands follow, kept as they
# are. What shakes is straightened.


def still(m, key, cell, w):
    """A slide that only shakes in place: a HOLD on its keys, keeping its ExTAP head and its AIR."""
    l = e.long(m, key); l.kind, l.points = 'HLD', [(l.tick, cell, w, True), (l.last, cell, w, True)]


# 46, 46.375, 50, 50.375: a key flicked up beside a short slide that shakes by 1.3 lanes every 4 ticks
# (0.01 s) while the other hand holds it: a HOLD where it starts and ends.
for m, cell in ((46, 12), (46.375, 4), (50, 0), (50.375, 8)): still(m, cell + 1, cell, 4)
# 99.75-100: two wide slides, one a hand, that shake by two lanes every 3 ticks: two HOLDs.
for cell in (1, 8): still(99.75, cell + 1, cell, 7)
# 102.25-103.5: the slides the hands take in turn (each flicked out at its end) shake by 1.3 lanes
# every 6 ticks; the last one (103.25) jumps all over the middle. HOLDs on their keys.
for m, cell in ((102.25, 0), (102.5, 11), (102.625, 6), (102.75, 11), (102.875, 0), (103.25, 6)): still(m, cell + 1, cell, 5)
# 122.25-123: three half-wide slides in turn that shake by 2.7 lanes every 3 ticks: the first two
# HOLDs; the last one held still to 122.75, then it runs to the left edge as in PJSK.
for m, cell in ((122.25, 8), (122.4167, 0)): still(m, cell + 1, cell, 8)
l = e.long(122.5833, 9); l.points = [l.points[0], (l.tick + 60, 8, 8, False), l.points[-1]]
# 39-39.333: the right hand flicks left off 11-16 at 39, the left hand flicks left off 6-11 at 39.167
# and off 0-5 at 39.333 (0.2 s). The draft counted 6-11 as the right hand's and kept the wrong ones:
# the left hand keeps its last, the right hand its only one.
e.air(39, 12, 'AUL'); e.air(39 + 1/6, 8, '')
save(e, 164, 36)
