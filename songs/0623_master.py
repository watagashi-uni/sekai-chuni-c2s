"""とうほう☆ワンダーランド MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# m7: the hourglass between the two inward lifts and the
# full-width trace has no judged ends. Draw its two edges.
# m8: both hands spread from that trace into the shaking pair.
# Keep the six-tick approach and all the original reversals.
e.drop(7, 7)
e.c.crushes.extend(trail(next(l for l in source.longs if l.tick == e.t(7)+1)))
e.cut(8, 8)
for side, x in enumerate((0, 12)):
    l = e.long(8 + 1/64, x)
    l.points[:0] = [(e.t(8), side*8, 8, True), (e.t(8)+3, 11*side, 5, False)]
    l.ex = True

# m9-12: walk a lane every 75 ms, then keep tracing the
# little one-lane oscillation in the guide with the same hand.
e.cut(9.5, 1)
e.clear(9.5, 12.01, ('FLK',))
e.slide((9.5, 0, 4), *((n.tick/384, *span(n.cell, n.width), n.tick % 96 == 0)
                       for n in source.notes if n.trace and e.t(9.5) < n.tick <= e.t(12)))

# m34: four parallel sweeps from the left. The first starts
# on a release, then every arrival coincides with the other
# hand setting off. Only the last runs to an actual right up.
e.c.lines.clear()
e.clear(34 + 1/384, 35)
e.cut(35, 13)
for i in range(4):
    a = e.t(34) + i*96
    pts = []
    for d in (24, 48, 72, 96):
        x, w = max(span(n.cell, n.width) for n in source.notes if n.tick == a+d and n.trace)
        pts.append((a+d, x, w, d == 96))
    if i == 0:
        e.long(33.5, 1).points.extend(pts)
    else:
        e.c.longs.append(Long('SLD', [(a, i%2, 4, True)] + pts, ex=True,
                              air='AIR' if i == 3 else ''))

# m45: the full-width critical rub is in 32nds. Keep the
# alternating sixteenths through the final up. The intervening
# traces reported by compare are part of those same strokes.
e.clear(45, 46.01, ('FLK',))
for i in range(1, 16):
    m = 45 + i/16
    e.add('FLK', m, 0, 16)
    e.note(m, 7).flick = 'RL'[(i-1)%2]
e.add('CHR', 46, 0, 16, air='AIR')

# m55 and 65: follow the gold taps in and out on the ground
# as the other hand lifts. Keep every reversal and both final
# left-to-right sweeps. The only side flick on a trace is m55.75.
for m, x, w in ((55.5, 12, 4), (65, 0, 5), (65.25, 11, 5), (65.5, 0, 5), (65.75, 0, 5)):
    e.cut(m, x)
    pts = [(n.tick/384, *span(n.cell, n.width), n.tick == e.t(m+.25))
           for n in source.notes if n.trace and e.t(m) < n.tick <= e.t(m+.25)]
    e.cut(m+.25, pts[-1][1])
    e.slide((m, x, w), *pts, ex=True, air='AUR' if m == 55.5 else '')

# m62: the full lifts alternate hands. m82: lift at the
# two outside hits 300 ms apart and leave the centre down.
e.air(62.5, 8, 'AUR')
e.air(82.25, 10)
e.air(82.375, 7, '')

# m85: the wide right flick leaves the other hand on the
# headless curve. Share the gold attack between them.
e.long(85, 7).ex = True

# 22 and 23: alternate the flicks over the rests, starting on the left.
for m, x, y in ((22.75, 1, 0), (23.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 38-43: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((38.75, 12, 7), (39.375, 11, 12), (40.75, 0, 4), (41.375, 0, 0), (42.75, 12, 11),
                (43.375, 0, 0)):
    e.line(m, x, m+0.25, y)
# 50, 56 and 58: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((50.625, 0), (56, 11), (56.375, 0), (56.75, 11), (58.625, 0)):
    e.line(m, x, m+0.25, x)
# 62 and 65: carry the right-hand flicks to the next hits while the
# left hand takes the long notes.
for m, x, y in ((62.875, 8, 11), (65, 11, 11)):
    e.line(m, x, m+0.25, y)
# 64: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((64, 11), (64.25, 0), (64.5, 11), (64.75, 0)):
    e.line(m, x, m+0.25, x)

# 30 and 32: the outward strokes reach the edge of the
# next short hold. Keep all six critical attacks in each
# group gold, including the first one, and the final left arc.
for m in (30, 32):
    for i in range(6): e.long(m + i/4, 11 if i % 2 else 0).ex = True
e.long(33.5, 0).ex = True
save(e, 623, 31)
