"""アンチサイノウ MASTER"""
from song import *
from draft import path, trail
e = start()

# 4-7: these four guides begin on plain taps. Carry each hand on
# the floor through all four traces, keeping the central reversals.
e.c.lines.clear()
for m, xs in ((4, (12, 11, 9, 11, 12)), (5, (0, 1, 3, 1, 0)),
              (6, (12, 9, 7, 9, 12)), (7, (0, 3, 5, 3, 0))):
    e.cut(m, xs[0])
    e.cut(m + .5, xs[-1])
    e.glide(4, *((m + i/8, x) for i, x in enumerate(xs)))

# 13: change hands on the next real strike across the middle.
# Protect the same-side tap 72 ms past the second moving tip.
l = e.long(13.125, 9)
l.points[:1] = [(l.tick, 9, 3, True), (l.tick + 2, 8, 4, False)]
e.kind(13.4375, 12, 'CHR')

# 27: five ups on the same two keys. Keep the hand aloft with
# three actions in between. The next taps rule out plates here.
e.cut(28, 11)
e.line(27.75, 11, 28, via=[(27.75 + i/16, 11, 2, 5, True) for i in (1, 2, 3)])

# 31: a full-panel tap leads through the strobing guide to one up.
e.cut(31.5, 8)
e.cut(31.875, 8)
g = next(g for g in e.source.longs if g.tick == e.t(31.5) and g.kind == 'GUIDE')
e.c.longs.append(Long('SLD', path(g), air='AIR'))

# 36 and 38: the zigzags are silent layers drawn over a real
# widening arm. Keep the drawing and only the one real attack.
for m in (36.25, 38.25):
    e.c.longs = [l for l in e.c.longs if l.tick != e.t(m) or l.air]
    g = next(l for l in e.source.longs if not l.head and l.tick == e.t(m))
    e.c.crushes.extend(trail(g))

# 39: the widening arm ends over the next tap just 72 ms later.
e.kind(39.5625, 1, 'CHR')

# 44-46: the moving arm crosses a genuine centre tap. The free
# hand takes the uncovered side of the tap beside the relay.
for m, x in ((44, 9), (45, 5), (46, 9)):
    n = e.note(m + .6875, 7)
    n.cell, n.width = x, 2

# 51, 53 and 55: an outward flick leads directly into a silent
# curve returning with the next flick. Follow it in the air; the
# other hand starts the only new floor note at this instant.
for m in (51, 53, 55):
    l = e.long(m, 8)
    e.c.longs.remove(l)
    e.line(m, 7, m+.5, via=[(t/384, x, w, 5) for t, x, w, v in l.points[1:-1]])
    e.c.lines[-1].points[-1] = (e.t(m+.5), 5, 6, 5, True)
save(e, 788, 30)
