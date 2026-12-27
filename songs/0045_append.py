"""39みゅーじっく！ APPEND"""
from song import *
from draft import span, stroke
e = start()
pjsk = load_pjsk(sys.argv[1])
# 0: the outer starts cross immediately over the centre trace. Keep
# the two paths and the rub between them. At 12.5 the two guides
# draw the edges of the figure between the releases and outward FLKs.
# 13-20: leave the taps overlapping the wide curves in place.
# 21.75-23.75: each arc runs on over two overlapping traces. At
# 25.5-28 four traces continue each turn. Keep the 1/128 steps as
# part of the original path, including the first trace at the tail.
for m in (21.75, 22.25, 22.75, 23.25, 23.75, 25.5, 26, 26.5, 27, 27.5, 28):
    t = e.t(m)
    l, = [g for g in e.c.longs if g.last == t]
    run = [n for n in pjsk.notes if n.trace and t < n.tick <= t + 12]
    assert len(run) == (2 if m < 24 else 4)
    e.clear(m, m + .04, ('FLK',))
    l.points.extend((n.tick, *span(n.cell, n.width), n is run[-1]) for n in run)
# 24.3125: the two unjudged streaks on the released side are
# decoration. Draw their centre lines without two extra presses.
for g in pjsk.longs:
    if g.tick == e.t(24.3125) and not g.head and not g.end:
        a, b = g.points
        e.drop(24.3125, int(a[1]))
        e.c.crushes.append(stroke(a[0], a[1] + a[2]/2, b[0], b[1] + b[2]/2))
# 24.5, 29, 31, 33: two branches share a start. At 28.5, 28.75
# and 42 a critical tap starts a sweep. Use yellow heads for both
# the shared presses and the critical sweeps.
for l in e.c.longs:
    if l.tick in {e.t(m) for m in (24.5, 28.5, 28.75, 29, 31, 33, 42)}:
        l.ex = True
# 59.5, 60 and 60.5: the outgoing hand sweeps out of the middle,
# the other strikes the opposite edge and swipes in over a trace.
# Keep the outward FLKs and start each incoming arc from the tap.
for m, a, b in ((59.5, 11, 8), (60, 0, 3), (60.5, 11, 8)):
    e.cut(m, a)
    e.cut(m + 6/384, b)
    l = e.long(m + 12/384, 7)
    l.points[:0] = [(e.t(m), a, 5, True), (e.t(m) + 6, b, 5, False)]
    l.ex = True

# 7, 21, 24 and 47: keep both hands up from the lifts to the next pair
# of hits.
for m, x, y in ((7, 0, 5), (7, 12, 11), (21, 0, 0), (21, 8, 11), (24.75, 3, 0), (24.75, 9, 12),
                (47.75, 0, 4), (47.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 10: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(10, 11, 10.25, 9)
save(e, 45, 26)
