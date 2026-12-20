"""folern EXPERT"""
from song import *
e = start()
guides = [g for g in e.source.longs if g.kind == 'GUIDE']

# 35-40: the raised hand is opposite the guide. Keep the
# slow inward strokes on the floor. 43-48, 71, 87, 95 and
# 105-112: follow the actual pickups and corners, including
# the narrow mirrored turns around the other hand's strip.
e.c.lines.clear()
for g in guides:
    m = g.tick/384
    if m < 35 or 99 <= m < 105: continue
    x, y = round(g.points[0][1]), round(g.points[-1][1])
    e.cut(m, x)
    e.cut(g.last/384, y)
    nodes = [(t/384, round(a)) for t, a, _, _ in g.points]
    if len(nodes) == 2:
        # The 16ths land a key apart. Put the relay on the
        # half beat and keep the strip the same width.
        mid = 3 if x == 0 else 8 if x == 11 else 9
        nodes.insert(1, (m + .125, mid))
    e.glide(round(g.points[0][2]), *nodes, ex=m in (95, 95.25))

# 16: the two lifts land together after the rest. At
# 35 and 39, alternate the lifting hand with the moving
# one. Each line returns to its own real slide head.
for k in (4, 10): e.line(16.375, k, 17, k if k == 10 else 1)
for base, first in ((35, 12), (39, 1)):
    for i in range(3):
        m, k = base + 3*i/8, first if i%2 == 0 else 13 - first
        e.kind(m, k, 'CHR')
        e.line(m, k, m + 3/8, k)
        e.long(m + 3/8, k).ex = True

# 10, 14, 29-32 and 99-104: leave room for a single
# quick brush, including both hands moving in parallel
# at 29 and 30. Follow the direction of each guide.
# Make the last two narrow flicks at 10 and 14 equal
# steps. On the leftward runs out of the right corner,
# round the last trace inward to avoid a short final step.
for m, k, x in ((10 + 7/12, 3, 2), (10.625, 1, 0),
                (14 + 7/12, 11, 11), (14.625, 12, 13)):
    e.place(m, k, x, 3)
for m in (30.5, 99.25, 100): e.place(m, 7, 6, 4)
for g in guides:
    m = g.tick/384
    if not (10 <= m < 32 or 99 <= m < 105): continue
    way = 'L' if g.points[-1][1] < g.points[0][1] else 'R'
    for n in e.c.notes:
        if n.kind == 'FLK' and g.tick < n.tick <= g.last: n.flick = way
save(e, 447, 30)
