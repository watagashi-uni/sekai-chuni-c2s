"""オーバーライド MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m10-15: plain taps lead into two ground zigzags each. Mark
# all four beats on the slide, keeping the other hand's rhythm.
e.c.lines.clear()
for g in source.longs:
    if g.kind == 'GUIDE' and 10 <= g.tick/384 < 16:
        m = g.tick/384
        x, w = span(*g.points[0][1:3])
        e.cut(m, x)
        e.cut(m+.5, x)
        e.slide((m, x, w), *((n.tick/384, *span(n.cell, n.width))
                              for n in source.notes if n.trace and g.tick < n.tick <= g.last))

# m33: follow both tails back out through their two traces.
e.clear(33.5, 33.52, ('FLK',))
for side, x in enumerate((0, 11)):
    l = e.long(33.25, x)
    for d in (3, 6):
        t = e.t(33.5) + d
        hit = sorted(span(n.cell, n.width) for n in source.notes if n.tick == t)[side]
        l.points.append((t, *hit, d == 6))

def traces(m, ticks):
    a = e.t(m)
    return [(n.tick, *span(n.cell, n.width), n.tick == a+ticks)
            for n in source.notes if n.trace and a < n.tick <= a+ticks]

# m35/39/43/47: the gold hit sweeps out through three steps
# in 28 ms. Keep the simultaneous taps on the opposite hand.
for bar in (35, 39, 43, 47):
    for m in (bar, bar+.25, bar+.5):
        n, = [n for n in source.notes if n.tick == e.t(m) and n.crit]
        e.clear(m, m+.03, ('FLK',))
        for t, x, w, _ in traces(m, 9):
            e.add('FLK', t/384, x, w, flick='L' if n.cell + n.width/2 < 8 else 'R')
# m45: the centre attack starts the two branches, no third tap.
# m49: one real press, then a widening trace head and two
# branches. Keep the original abrupt width changes, and do
# not ask for another press either at the step or the fork.
e.drop(49, 8)
e.drop(49.375, 8)
e.cut(45, 7)
for l in e.c.longs:
    if l.tick == e.t(45) and l.points[1][1] > 5:
        l.ex = True
    if l.tick == e.t(49.5):
        l.ex = True
        old = l.points
        l.points = [old[0]]
        for (t, x, w, _), pt in zip(old, old[1:]):
            if (x, w) != pt[1:3]:
                l.points.append((pt[0]-2, x, w, False))
            l.points.append(pt)
        # The two arms start together. Stagger only the hidden
        # controls so the c2s reader keeps the two paths apart.
        left = l.points[0][1] < 8
        l.ex = not left
        l.points[:0] = [(e.t(49), 5, 6, True),
                        (e.t(49.375) - (2 if left else 3), 5, 6, False),
                        (e.t(49.375) + (0 if left else 1), 4, 8, left),
                        (e.t(49.5) - (2 if left else 3), 4, 8, False)]

# m50-56: all four short swipes run onto a hold. The first
# two point inwards. Protect the heads under the moving hands.
for bar, x, direction in ((50, 5, 'R'), (52, 7, 'L'), (54, 0, 'L'), (56, 12, 'R')):
    e.note(bar+.4375, 4 if bar in (50, 54) else 10).flick = direction
    e.long(bar+.5, x).ex = True

# m59/63/65/67/71: each sweep goes into the next strip in
# 37 or 74 ms. At m59 and 63 the second starts from the end
# of the first. Elsewhere there is a real fresh tap each time.
for bar in (59, 63, 65, 67, 71):
    delay = 24 if bar == 65 else 12
    for i in range(3 if bar == 65 else 2):
        m = bar + i/4
        l = e.long(m + delay/384, 7)
        e.clear(m, m+delay/384, ('FLK',))
        run = traces(m, delay-1)
        if bar in (59, 63) and i == 1:
            first = e.long(m, 1 if bar == 59 else 13, end=True)
            first.points.extend(run + l.points)
            first.air = l.air
            e.c.longs.remove(l)
        else:
            x = 0 if (bar in (59, 67)) != (i == 1) else 11
            n = e.note(m, x)
            e.cut(m, x)
            l.kind = 'SLD'
            l.ex = n.kind == 'CHR'
            l.points[:0] = [(n.tick, n.cell, n.width, True)] + run

# 1: open out from the paired flicks to the next chord.
e.line(1.75, 4, 2, 0)
e.line(1.75, 8, 2, 12)
# 59-63 and 69: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((59, 11), (61.5, 0), (63, 0), (69.5, 11)):
    e.line(m, x, m+0.25, x)
# 59-71: sustain the slide releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((59.5, 0), (63.5, 11), (67.5, 11), (71.5, 0)):
    e.line(m, x, m+0.25, x)
# 60-72: hold both lifts up to the next chord.
for m in (60, 64, 68, 72):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 11, m+0.25, 11)
# 84 and 88: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((84, 11, 8), (88, 0, 0)):
    e.line(m, x, m+0.25, y)

# 54.5 and 56.5: each mirrored stroke reaches two keys into the
# centre attack 74 ms later. Keep the hit in place.
for m in (54.5, 56.5): e.kind(m, 5, 'CHR')
save(e, 521, 31)
