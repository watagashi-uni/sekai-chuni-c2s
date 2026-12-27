"""東京サマーセッション MASTER"""
from song import *
from draft import guard, path, trail
e = start()

# 4-9: keep both lifts in the 188 ms doubles. The other hand stays
# free for the response. The three closing flicks alternate at 84.75.
for m, k in ((4, 1), (5, 10), (6, 6), (7, 13), (7.5, 1), (8, 9), (9, 6)):
    e.air(m, k)
e.air(84.75, 1, 'AUL')

# 11, 15, 17 and 21: these are small oscillations under one hand,
# not aerial actions or strings of taps. Keep each reversal visible.
e.c.lines.clear()
for a, x, d, w, steps, step, ex in (
        (11.5, 0, 1, 3, 8, 1/32, False), (15.25, 13, -1, 3, 8, 1/32, False),
        (17.375, 7, 1, 4, 2, 1/16, True), (21.25, 0, 1, 4, 3, 1/16, True)):
    e.clear(a, a + steps*step + .001, keys=(x - 1, x + w + 1))
    e.glide(w, *((a + j*step, x + (j % 2)*d) for j in range(steps+1)), ex=ex)

# 18-19: slide the right tap out to the trace head and stay there.
# The gold guide after the centre hold is one short outward movement.
e.cut(18.125, 12)
e.cut(18.1875, 13)
e.drop(18.25, 14)
e.glide(3, (18.125, 11), (18.25, 13), (18.5, 13))
e.clear(19.125, 19.375)
e.glide(3, (19.125, 9), (19.25, 12), ex=True)

# 22-23: one hand follows a diagonal down to the left, then holds the
# stationary centre traces. Only the last one has an up flick.
e.cut(22.375, 7)
e.cut(22.875, 1)
e.glide(3, (22.375, 7), (22.625, 4), (22.875, 1))
e.clear(23.5, 23.875)
e.hold(23.5, 23.75, 7, 2, air='AIR')

# 32, 34: the extra holds duplicate the flat parts of the guides.
# Keep both strips and mark the pulses and the start of the shift.
for m in (32, 34):
    for x in (5, 11):
        e.drop(m + .625, x)
        l = e.long(m + .5, x)
        l.points = [(t, a, w, shown or t <= e.t(m + .75)) for t, a, w, shown in l.points]

# 39.75: one gold attack feeds the leftward sweep, lifting from its tip.
l = e.long(39.75, 12)
l.ex, l.air = True, 'AUL'

# 44.875-45.5: the silent joins flare across both positions over a wide
# contact trace. Preserve the five alternating stops and their breathing
# edges. Only the first one has an attack.
parts = sorted((l for l in e.c.longs if e.t(44.875) <= l.tick < e.t(45.5)),
               key=lambda l: l.tick)
for l in parts[1:]:
    first = parts[0]
    first.points[-1] = (l.tick, 0, 8, True)
    first.points.extend(l.points[1:])
    e.c.longs.remove(l)

# 56, 60: follow the original eased guides from the right tap, then
# keep the hand down for the full repeated rhythm. The left hand has its
# own held ribbon when the right lifts at 58 and 62.
for m in (56, 60):
    g = next(l for l in e.source.longs if l.kind == 'GUIDE' and l.tick == e.t(m))
    e.cut(m, 9)
    pulses = sorted(n.tick for n in e.c.notes if g.tick < n.tick <= g.last and n.kind == 'FLK')
    e.clear(m, m + 2.01, ('FLK',))
    arc = [p for p in path(g) if p[0] <= g.points[1][0]]
    e.c.longs.append(Long('SLD', arc + [(t, 13, 3, True) for t in pulses], air='AIR'))
# 59: the critical trace overlaps the edge of the gold attack 23 ms earlier.
e.cut(59 + 1/64, 14)
e.cut(59, 12)
e.hold(59, 59 + 1/64, 12, 4, ex=True)

# 72: the full-width guide in the speed jump is a silent flash.
e.c.crushes.extend(trail(next(g for g in e.source.longs if g.tick == e.t(72))))

# 3.625: six separate shrinking attacks alternate hands, with the
# opposite press filling each rest. Don't merge them into two long notes.
hits = [l for l in e.c.longs if e.t(3.625) <= l.tick < e.t(4)]
for l in hits: e.c.longs.remove(l)
finish(e.source, e.c)
# The wide right contact can graze the next left attack before release.
for l in hits:
    if l.tick in (e.t(3.75), e.t(3.875)): l.ex = True
e.c.longs.extend(hits)

# 7, 24, 40, 41 and 46: sustain the flicks over the offbeats on the
# other side. Land on the next tap for that hand.
for m, x, y in ((7.125, 12, 9), (7.625, 0, 4), (24, 0, 4), (40.25, 12, 8), (41.25, 12, 12),
                (46.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 12, 14 and 45: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((12.75, 0, 3), (14.75, 12, 11), (45.25, 12, 8)):
    e.line(m, x, m+0.25, y)
# 40: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(40, 0, 40.25, 0)
# 56, 58 and 62: sustain the releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((56, 0, 1), (58, 13, 11), (62, 13, 8)):
    e.line(m, x, m+0.25, y)
# 64: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(64, 0, 64.25)
e.line(64, 8, 64.25, 11)
# 73 and 81: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((73.25, 0, 0), (73.75, 0, 0), (81.25, 9, 9), (81.75, 9, 12)):
    e.line(m, x, m+0.25, y)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 621, level=30)
