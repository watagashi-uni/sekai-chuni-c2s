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

# 8: hold both lifts up to the next chord.
e.line(8.75, 0, 9, 0)
e.line(8.75, 12, 9, 11)
# 21 and 25: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((21, 0, 0), (25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 25, 26 and 27: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((25.875, 11, 8), (26.875, 0, 4), (27.875, 11, 8)):
    e.line(m, x, m+0.25, y)
# 37: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(37, 0, 37.25, 0)
# 45: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(45, 8, 45.25, 11)
# 65-70 and 86: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((65, 0, 0), (66, 11, 11), (69, 11, 11), (70, 0, 0), (86.75, 0, 4)):
    e.line(m, x, m+0.25, y)
# 84: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(84.25, 0, 84.5, 4)
save(e, 447, 30)
