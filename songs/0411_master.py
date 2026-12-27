"""世界を照らすテトラッド MASTER"""
from song import *
e = start()

# m5.5. These eight traces reverse every step in place.
# Keep all eight flicks and alternate their directions.
for n in e.c.notes:
    if e.t(5.5) < n.tick <= e.t(5.75) and n.kind == 'FLK':
        n.flick = 'L' if n.cell == 3 else 'R'

# m34-35 and 38. Both hands have two ups 194 ms apart.
# Keep the two pairs of ground hits and lift on the second.

# m72. Each outer tap starts a sweep through three traces
# 48 ms apart. Swipe straight through all three flicks. Leave
# the eight taps and the two longer turns at 73 in place.
for n in e.c.notes:
    if e.t(72) <= n.tick < e.t(73) and n.kind == 'FLK':
        n.flick = 'LR'[(n.tick - e.t(72)) // 48 % 2]

# 13, 28, 34 and 35: keep both hands up from the lifts to the next pair
# of hits.
for m, x, y in ((13.75, 0, 0), (13.75, 12, 12), (28, 4, 5), (28, 8, 12), (34.75, 0, 0), (34.75, 8, 12),
                (35.75, 0, 0), (35.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 18: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(18.9375, 0, 19.25, 5)
# 49, 53 and 57: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((49.5, 0, 0), (53, 11, 8), (57.5, 8, 8)):
    e.line(m, x, m+0.25, y)
# 50 and 58: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((50, 12), (58, 0)):
    e.line(m, x, m+0.1875, x)
# 50 and 58: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((50.875, 8, 8), (58.875, 0, 4)):
    e.line(m, x, m+0.25, y)
save(e, 411, 31)
