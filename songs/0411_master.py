"""世界を照らすテトラッド MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m5.5. These eight traces reverse every step in place.
# Keep all eight flicks and alternate their directions.
for n in e.c.notes:
    if e.t(5.5) < n.tick <= e.t(5.75) and n.kind == 'FLK':
        n.flick = 'L' if n.cell == 3 else 'R'

# m34-35 and 38. Both hands have two ups 194 ms apart.
# Keep the two pairs of ground hits and lift on the second.

# m72. Each outer tap starts a sweep through three traces
# 48 ms apart. Run beyond the guide to the third trace,
# keeping the eight attacks and the two longer turns at 73.
e.clear(72, 73)
for i in range(8):
    t = e.t(72)+48*i
    pts = [(n.tick/384, *span(n.cell, n.width), False) for n in source.notes
           if t <= n.tick < t+48]
    e.slide(pts[0][:3], *pts[1:-1], pts[-1][:3])
save(e, 411, 31)
