"""はぐ MASTER"""
from song import *
from draft import span, glide_points
e = start()
e.c.lines.clear()
# 1-5: follow each opening guide from the real strike through
# both pauses and the reversal. Only the final trace rises.
e.clear(1, 5, ('FLK',))
e.cut(5, 8)
e.c.longs = [l for l in e.c.longs if not e.t(1) <= l.tick < e.t(5)]
for g in e.source.longs:
    if g.kind == 'GUIDE' and e.t(1) <= g.tick < e.t(5):
        path = [(t/384, span(x, w)[0]) for t, x, w, v in g.points]
        e.cut(*path[0])
        e.glide(3, *path, air='AIR' if g.last == e.t(5) else '')

# 10-16: return from the paired ups to the two short holds in
# succession. Follow the two later single lifts into the chords.
for x, b, y in ((0, 11, 5), (13, 11.125, 8)):
    e.kind(10.75, x, 'CHR')
    e.long(b, y).ex = True
    e.line(10.75, x, b, y)
e.long(17, 8).ex = True
for m, x, y in ((12.75, 11, 5), (16.75, 12, 8), (52.75, 7, 4), (58.75, 11, 13)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 23 and 47: one arm goes through both crosses. The guide
# between them reaches the trace head with no release. Keep
# the other hand's second attack separate, and follow the
# last traces inward from the far tip without rubbing on it.
for m, xs in ((23, (0, 1, 3, 4, 5, 12, 11, 9, 8, 7)),
              (47, (12, 11, 9, 8, 7, 0, 1, 3, 4, 5))):
    e.clear(m, m+.51, ('FLK',))
    a = e.long(m+.125, xs[0], end=True)
    b = e.long(m+.25, xs[4])
    for offset, run in ((.125, xs[:5]), (.375, xs[5:])):
        knots = [(e.t(m+offset+i/32), x) for i, x in enumerate(run)]
        a.points.extend(glide_points(knots, 4, set())[1:])
        if offset == .125:
            a.points.extend(b.points[1:])
    e.c.longs.remove(b)

# 33-34 and 40-41: play the guided returns on the floor.
# Keep the pauses, corner timings and actual taps between them.
# The left guide at 41.625 already includes the short wait;
# adding another hold at its end would need a third hand.
e.drop(41+17/24, 0)
for m, xs in ((33.125, (7, 5, 4, 3)), (34+5/24, (3, 4, 5, 7, 8, 7, 5, 4)),
              (40, (13, 11, 8, 5, 8, 11)), (40.25, (8, 5, 3, 0, 3, 5)),
              (40.5, (8, 11, 13, 11, 8, 5)), (41.125, (11, 13, 11, 8)),
              (41.625, (5, 3, 0, 0, 0, 0, 5))):
    e.cut(m, xs[0])
    e.cut(m+(len(xs)-1)/24, xs[-1])
    e.glide(3, *((m+i/24, x) for i, x in enumerate(xs)))
# 39: each edge tap feeds a short slide to the centre and
# stays there as the other hand starts the opposite leg.
e.clear(39, 40.01, ('FLK',))
for i in range(4):
    m = 39+i/4
    x, y = (0, 5) if i%2 else (13, 8)
    e.cut(m, x)
    if i < 3:
        e.drop(m+5/24, y)
    e.slide((m, x, 3), (m+.125, y, 3), (m+.25, y, 3))

# 56: two fast swipes leave the short hold and tap. The third
# goes into a trace-headed hold, so join the attack to its body.
e.cut(56.75, 5)
e.cut(56.75+1/64, 3)
arm = e.long(56.75+1/32, 0)
arm.kind = 'SLD'
arm.points.insert(0, (e.t(56.75), 5, 4, True))
# 59-60: the six short 83 ms one-way swipes fit directly
# between the opposite hits. Keep the narrow original taps.
for m in (59, 60):
    for i in (2, 5, 8):
        t = e.t(m+i/24)
        arm = next(l for l in e.c.longs if l.tick == t)
        _, x, w, _ = arm.points[0]
        end, y, width, _ = arm.points[-1]
        e.c.longs.remove(arm)
        e.add('TAP', t/384, x, w)
        e.add('FLK', end/384, y, width, flick='L' if y < x else 'R')

# 10 and 40: the two hands pass adjacent lanes less than
# 84 ms apart. A broad touch can catch the new arm early.
e.long(10.5, 5).ex = True
e.long(40.5, 8).ex = True

# 15: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(15.75, 11, 16, 12)
# 19 and 27: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((19, 0, 0), (27, 12, 11)):
    e.line(m, x, m+0.125, y)
# 26 and 50: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((26.875, 0, 5), (50.875, 11, 11)):
    e.line(m, x, m+0.125, y)
# 34: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(34.75, 0, 35, 0)
# 43: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(43, 11, 43.125, 12)
save(e, 429, 29)
