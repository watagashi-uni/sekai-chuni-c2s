"""混沌ブギ MASTER"""
from song import *

e = start()

# m29/31/33: the zigzags are on the floor. Stop on the last
# trace, leaving an eighth for the fresh strike on the curve.
e.c.lines.clear()
for m, x, y, z in ((29, 0, 5, 3), (31, 12, 7, 9)):
    e.cut(m, x)
    e.glide(4, (m, x), (m+.25, y), (m+.375, z))
e.cut(33, 0)
e.glide(4, (33, 0), (33.125, 4), (33.25, 0), (33.375, 4))

# m36-43: all the headless arcs stay connected through the
# speed-up in the melody. Both lifts last through the rest.
# The left returns to the middle for the outward swipe,
# while the right lands straight down beside it.
e.line(43, 0, 44, 5)
e.line(43, 11, 44, 12)

# m60-66: a single brush carries through both narrow traces,
# even when the motion points towards the middle.
for m, way in ((61, 'R'), (62, 'L'), (65, 'R'), (66, 'L')):
    for n in e.c.notes:
        if e.t(m) < n.tick < e.t(m + 1/16) and n.kind == 'FLK':
            n.flick = way

# m68/69, 72/73: swipe out from the directional gold notes
# through the two traces, just as in m44. No lift mid-swipe.
for m in (68, 69, 72, 73):
    e.air(m, 8, '')
    e.air(m + .25, 8, '')

# m84-87: keep the four taps crossing each long arc. The
# tapping hand passes to the opposite side of the moving hand.

# m90: all four sweeps take 79 ms each. Strike on the right
# then brush across, keeping the four traces in the same stroke.
for m in (90, 90.25, 90.5, 90.75):
    e.swipe(m, 12, 'L', head='TAP')

# 8-13: sustain the flicks over the offbeats on the other side. Land on
# the next tap for that hand.
for m, x, y in ((8, 0, 0), (8.25, 11, 8), (9, 11, 12), (9.25, 0, 4), (12, 11, 12), (12.25, 0, 4),
                (13, 0, 0), (13.25, 11, 8)):
    e.line(m, x, m+0.25, y)
# 29, 31 and 33: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x in ((29.25, 11), (31.25, 0), (33.25, 11)):
    e.line(m, x, m+0.25, x)
# 54, 55 and 58: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((54.5, 0, 3), (54.5, 11, 9), (55.375, 0, 3), (55.375, 11, 9), (58.625, 0, 0),
                (58.625, 12, 12)):
    e.line(m, x, m+0.25, y)
# 70, 71 and 74: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((70.5, 0, 0), (70.5, 11, 11), (71.375, 0, 3), (71.375, 11, 9), (74.625, 0, 0),
                (74.625, 11, 12)):
    e.line(m, x, m+0.25, y)
# 81 and 82: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((81.75, 0), (82.75, 11)):
    e.line(m, x, m+0.25, x)
# 84: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(84, 0, 84.25, 3)
save(e, 499, 30)
