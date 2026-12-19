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
e.kind(43, 0, 'CHR')
for x in (0, 11):
    e.line(43, x, 44)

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

save(e, 499, 30)
