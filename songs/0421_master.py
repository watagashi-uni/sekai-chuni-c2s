"""CR詠ZY MASTER"""
from song import *
e = start()
# The column in the middle is a rhythm of its own (bars 0-3, 15, 19 and
# 48-50): a trace on every note of it, some gold. Each is a flick
# on two keys. The draft lifts an AIR line between any two of them.
middle = [n.tick for n in e.source.notes if n.trace and 6 < n.cell < 7 and n.width < 3 and not e.t(3) <= n.tick < e.t(15) and n.tick != e.t(1+31/32)]
e.c.lines = [l for l in e.c.lines if l.points[0][0] not in middle]
e.c.longs = [l for l in e.c.longs if not (l.tick in middle and l.points[0][1:3] == (7, 2))]
e.c.notes = [n for n in e.c.notes if not (n.tick in middle and n.cell == 7 and n.width == 2)]
for t in middle:
    if t != e.t(1+15/16): e.add('FLK', t/384, 7, 2)
# 1.94: three of them within 0.12 s, the finger just stays.
e.c.notes = [n for n in e.c.notes if n.tick != e.t(2)]
e.hold(1+15/16, 2, 7, 2, ex=True)
e.ground(4, 47.9)
e.flow(4, 47.9)

# The guide behind them jumps aside after each trace, or stands
# still under the slides that run into it.
e.c.crushes = [p for p in e.c.crushes if e.t(4) <= p.tick < e.t(15) or e.t(20) < p.tick < e.t(48)]
for g in e.source.longs:
    if g.kind == 'GUIDE' and 6 < g.points[0][1] < 7 and g.points[0][2] < 3: e.draw(*((t/384, x+w/2) for t, x, w, _ in g.points))
# 3: four gold chords, closing in, on a shape that breathes with them.
g = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(3))
for side in (0, 1): e.draw(*((t/384, x+side*w) for t, x, w, _ in g.points), color='YEL')

# 24-26 and 28-30: HEY, written behind the chord on the first beat.
e.c.crushes = [p for p in e.c.crushes if p.color != 'YEL' or p.tick < e.t(4)]
a, b, c = 1/24, 14/192, 5/48
for m in (24, 25, 26, 28, 29, 30):
    x = min(g.points[0][1] for g in e.source.longs if g.kind == 'GUIDE' and e.t(m) < g.tick < e.t(m+1/8))
    for line in (((a, .7), (c, .7)), ((a, 3.3), (c, 3.3)), ((b, .7), (b, 3.3)),                      # H
                 ((a, 9.3), (a, 5.7), (c, 5.7), (c, 9.3)), ((b, 5.7), (b, 8)),                        # E
                 ((a, 12.7), (b, 12.7), (c, 11.3)), ((b, 12.7), (c, 14))):                            # Y
        e.draw(*((m+t, x+k) for t, k in line), color='YEL')
# 25.25-26: CRAZY, a letter cut out of each broad strip.
e.c.crushes = [p for p in e.c.crushes if not (e.t(25.25) < p.tick < e.t(25.9) and p.color == 'BLK')]
T = 1/96
for m, *lines in ((25.25, ((2, 8), (3.5, 4), (6, 2.7), (8.5, 4), (10, 8))),
                  (25.375, ((2, 8), (10, 8)), ((2, 13.3), (6, 8), (6, 11), (8, 13.3), (10, 11), (10, 8))),
                  (25.5, ((2, 2.7), (10, 5.3), (2, 8)), ((5, 3.7), (5, 7))),
                  (25.625, ((10, 6.7), (10, 14.7), (2, 6.7), (2, 14.7))),
                  (25.75, ((2, 2.7), (10, 8)), ((6, 5.3), (10, 2.7)))):
    for line in lines: e.draw(*((m+t*T, x) for t, x in line), color='BLK')

# Every HEY: both hands go up on the chord and down on the next beat.
for m, *to in ((24, 6, 13), (26, 6, 13), (28, 1, 6), (29, 1, 6), (30, 6, 13)):
    for x, y in zip((2, 13), to): e.line(m, x, m+1/4, y)
e.line(25, 2, 25.25, 2); e.line(25, 13, 25.375, 13)

# 40 and 44: a gold key and, 16 ms later, a broad strip without a strike
# beside it. The hand rolls into it.
for m, x in ((40.0625, 1), (40.3125, 13), (40.5625, 1), (44.0625, 13), (44.3125, 1), (44.5625, 13)):
    e.carry(m, x, (m+1/48, 5, 6))

# 4, 6 and 7: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((4.5, 0, 0), (6.5, 8, 13), (7.5, 0, 3)):
    e.line(m, x, m+0.25, y)
# 5 and 7: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((5, 0, 5), (7, 8, 11)):
    e.line(m, x, m+0.1875, y)
# 5 and 7: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((5.75, 0, 5), (7.75, 8, 8)):
    e.line(m, x, m+0.125, y)
# 10: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(10.25, 8, 10.5625, 8)
save(e, 421, 28)
