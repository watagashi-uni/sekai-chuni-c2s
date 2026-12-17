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
save(e, 411, 31)
