"""バカ通信 MASTER"""
from song import *
from draft import span, trail

e = start()

# m1/3/29/46/84: the gold hit supplies the head of the strip
# underneath. Keep the shapes and the lettering intact.
for m in (1, 3, 29, 46, 84):
    e.cut(m, 0)
    e.long(m, 0).ex = True

# m2/4/48/56/86/88: the horizontal trace and its tap are
# exactly together. Take the directed lift on that hit.
for m in (2, 4, 48, 56, 86, 88):
    for t in (m+.625, m+.75):
        f = next(n for n in e.source.notes if n.tick == e.t(t) and n.trace)
        e.clear(t, t+1/384)
        e.add('TAP', t, *span(f.cell, f.width), air='AU'+f.flick)

# m5/59/97: one central hit opens into two headless arcs.
# Share its keys between the hands just at the start.
for m in (5, 59, 97):
    e.cut(m, 4)
    pair = sorted((l for l in e.c.longs if l.tick == e.t(m)), key=lambda l: l.points[-1][1])
    for l, x in zip(pair, (4, 8)):
        l.points[:1] = [(l.tick, x, 4, True), (l.tick+2, *l.at(l.tick+2), False)]
        l.ex = True

# m8/62/106: taps lead along a zigzag of three traces,
# with a turn at every step. The other hand keeps tapping.
# m46: the right hand stays down right up to the double UP.
e.c.lines = [l for l in e.c.lines if l.points[0][0] not in
             {e.t(m+.5) for m in (8, 46, 62, 106)}]
for m, xs in [(8, (0, 4, 1, 5)), (62, (12, 8, 11, 7)), (106, (0, 4, 1, 5))]:
    e.cut(m+.5, xs[0])
    e.cut(m+.875, xs[-1])
    e.slide(*[(m+.5+i/8, x, 4) for i, x in enumerate(xs)])

# m14: the free hand crosses the held middle once each way.
e.note(14.125, 3).flick = 'R'
e.note(14.375, 11).flick = 'L'

# m22-26: the two long guides close into a frame around the
# trill. Draw just the outside edges; both hands play inside.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(22.5):
        right = g.points[0][1] > 0
        ts = [e.t(22.5+i/32) for i in range(13)] + [e.t(25.875+i/32) for i in range(9)]
        e.draw(*[(t/384, sum(g.at(t)) if right else g.at(t)[0]) for t in ts])

# m41: runs of repeated UPs alternate sides. Start the right
# line on the real slide release and land the left on its tap.
# Each plate is a repeated UP, never an extra beat.
e.clear(41, 42.5625, ('FLK',))
e.add('CHR', 41, 1, 7)
e.line(41, 1, 42.5, 1)
e.line(41, 12, 42.5, via=[(41.25, 8, 7, 5)])
e.c.lines[-1].points[-1] = (e.t(42.5), 8, 8, 5, True)
for n in e.source.notes:
    if e.t(41) < n.tick < e.t(42.5) and n.trace and n.flick == 'U':
        e.plates((n.tick/384, *span(n.cell, n.width), 5))

# m43-45/81-83: the guides over the paired hits form two
# rising staircases. There are no other notes inside them.
for g in e.source.longs:
    if g.kind == 'GUIDE' and (43 <= g.tick/384 < 45 or 81 <= g.tick/384 < 83):
        e.c.crushes.extend(trail(g))

# m46/84: the right hand travels along four traces while the
# left holds. At m46 it stops and lifts. At m84 it sweeps out
# past the other tail, including the two-key step.
e.clear(46.25, 46.76)
e.slide((46.25, 5, 3), (46+1/3, 7, 4), (46+5/12, 9, 4),
        (46.5, 12, 4), (46.75, 12, 4), ex=True, air='AIR')
# The first m84 trace lies under the left hold. Only the
# remaining three travel beyond the held keys.
e.cut(84.25, 5)
for i in range(1, 4):
    n = e.note(84.25+i/12, (8, 11, 13)[i-1])
    n.kind, n.flick = 'FLK', 'R'

# m47-50/55-58: the small edge traces finish the same swipe.
# Keep them, and swipe straight out from the gold taps in 62 ms.
for m in (47, 49, 55, 57):
    way = 'L' if m in (47, 55) else 'R'
    n = e.note(m+.9375, 3 if way == 'L' else 11)
    n.kind, n.flick = 'FLK', way
    e.swipe(m+1.375, 7, way, head='CHR')

# m75/76: each real tap has a little pulse of traces directly
# on it. Follow the straight guide edges to the turn and back.
# Keep all six separate attacks and the taps alongside them.
for a in (75, 75.25, 75.5, 76, 76.25, 76.5):
    x, w, peak = (0, 4, 7) if a < 76 else (9, 7, 4)
    e.cut(a, x)
    e.clear(a, a+49/384, ('FLK',))
    e.slide((a, x, w), (a+1/16, 0 if x == 0 else 12, peak), (a+1/8, x, w), ex=True)

# m77/78: rub inwards off the edge tap while the centre lifts.
for m, way in [(77.25, 'R'), (77.75, 'L'), (78.25, 'R'), (78.75, 'L')]:
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m+1/16) and n.kind == 'FLK':
            n.flick = way

# m79-80: the left hand repeats UPs while the right is held.
# Let the final full-width UP reach both hands. Leave the right
# quarter clear for the key that follows the last two plates.
e.clear(79, 80.5625, ('FLK',))
e.add('CHR', 79, 0, 7)
e.line(79, 0, 80.5, via=[(79.5, 0, 8, 5), (80, 0, 11, 5)])
e.c.lines[-1].points[-1] = (e.t(80.5), 0, 11, 5, True)
e.long(79, 11).air = 'AIR'
for n in e.source.notes:
    if e.t(79) < n.tick < e.t(80.5) and n.trace and n.flick == 'U':
        e.plates((n.tick/384, 0, min(11 if n.tick >= e.t(80.375) else 16, round(n.width)), 5))

# m103-104: one full hit, then the guide draws in and opens
# out through six centred critical traces. Keep both sides even.
e.clear(103, 104.51)
e.glide(1, (103.125, 5), (103.25, 5), (103.5, 5), (103.75, 4),
        (104, 3), (104.25, 1), (104.5, 0))
l = e.c.longs[-1]
l.points = [(e.t(103), 0, 16, True)] + [(t, x, 16-2*x, v and t > e.t(103.125)) for t, x, _, v in l.points]

# 10, 64, 108 and 112: alternate the flicks over the rests, starting on
# the right.
for m, x, y in ((10.75, 8, 12), (64.75, 5, 0), (108.75, 8, 9), (112.5, 3, 4)):
    e.line(m, x, m+0.25, y)
# 27: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(27.75, 0, 28, 0)
# 36 and 37: carry the right-hand flicks to the next hits while the
# left hand takes the offbeats.
for m, x, y in ((36.25, 8, 12), (37.5, 9, 8)):
    e.line(m, x, m+0.25, y)
# 39: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((39.25, 1), (39.5, 11), (39.75, 1)):
    e.line(m, x, m+0.25, x)
# 74: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(74.25, 3, 74.5, 0)
# 92, 93 and 95: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((92.25, 0, 0), (93, 0, 0), (93.25, 12, 11), (93.5, 0, 0), (95, 8, 8), (95.25, 4, 1),
                (95.5, 8, 8), (95.75, 1, 0)):
    e.line(m, x, m+0.25, y)

# 26.75: the penultimate flick is still on the right. The left takes
# the final up, preserving the alternating pattern through the widening
# keys.
e.air(26.75, 3, 'AUR')
save(e, 793, 31)
