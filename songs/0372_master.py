"""天樂 MASTER"""
from song import *
e = start()
# 2 and 7: hold the left up until the next left-hand pickup.
e.kind(2.5, 0, 'CHR')
e.line(2.5, 0, 3.0625, 5)
e.long(8, 0).ex = True
e.line(7.5, 0, 8, 0)

# 56-68: at each row of two traces the long arm flicks out.
# The other hand leaves its short hold via the plain trace
# and slides down the guide into the headless continuation.
# Keep both arcs, including the extra turn at 68. Do not hit
# the half-width traces again while the hands are already down.
for m, x, side in ((56, 4, 12), (58, 7, 0), (60, 5, 12), (62, 5, 0),
                   (64, 0, 12), (66, 11, 0), (68, 0, 12)):
    t = e.t(m+.75)
    e.clear(m+.75, m+.8, ('FLK',))
    outgoing, incoming = e.long(m, x), e.long(m+.5, side)
    outgoing.air = 'AUL' if side else 'AUR'
    if m < 60:
        other = e.long(m+.75, 7)
        tail = other.points
        e.c.longs.remove(other)
    else:
        tail = [p for p in outgoing.points if p[0] >= t]
        outgoing.points = [p for p in outgoing.points if p[0] <= t]
        if m < 64:
            outgoing.kind = 'HLD'
    landing = Long('SLD', tail).at(t+24)
    incoming.kind = 'SLD'
    incoming.points[-1] = (t, 8 if side else 0, 8, True)
    incoming.points.insert(1, (t-2, side, 4, False))
    incoming.points.append((t+24, *landing, False))
    incoming.points.extend(p for p in tail if p[0] > t+24)

# 82: the broad up spans the rest. 103 and 131: lift from both
# curves, without disturbing the width pulses before the tips.
e.kind(82.875, 0, 'CHR')
e.line(82.875, 0, 84)
for m, x, b in ((103.5, 4, 104), (131.5, 8, 132.6875)):
    e.line(m, 0, b, 0)
    e.line(m, x, b, 12)
for x, b, y in ((0, 111.375, 4), (12, 111.25, 8)):
    e.kind(110.875, x, 'CHR')
    e.line(110.875, x, b, y)
save(e, 372, 29)
