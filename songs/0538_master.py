"""オールセーブチャレンジ MASTER"""
from song import *
e = start()

# 0, 4 and 9: the free hand can stay up beside the first
# two arcs. The two strips at 9.5 meet on a single lift.
for m, k, end in ((0, 5, 5), (4, 11, 7)):
    e.kind(m, k, 'CHR')
    e.line(m, k, m + .5, end)
e.line(9.5, 6, 10, 1)

# 2: each gold hit overlaps the trace 22 ms later. The
# left hand can stay down while the other follows the curve.
for i in range(4):
    m = 2 + i/4
    n = next(n for n in e.c.notes if n.tick == e.t(m))
    e.clear(m, m + 1/32)
    e.hold(m, m + 1/64, n.cell, n.width, ex=True)

# 12, 16, 56 and 60: the two outward flicks can be brushed
# straight off the tip. At 25.25 the next tap is immediately
# beside the end of the stroke. Guide that hand back without
# rubbing over the other hand's landing.
e.cut(25.25, 12)
e.clear(25.3125, 25.5, ('FLK',))
e.glide(5, (25.25, 11), (25.3125, 8), (25.375, 6))

# 35, 37 and 39: the free hand taps the exposed side of
# the full-width gold hits. Keep the moving strips intact.
# 43, 46 and 47: put the outward flicks on the exposed keys
# immediately beside the tips. Restore the alternating lifts.
for m, k, x in ((43 + 13/96, 12, 12), (46 + 17/64, 12, 12),
                (46 + 33/64, 1, 0), (47 + 13/96, 1, 0)):
    e.place(m, k, x, 4)
e.air(45.625, 12)
e.air(47.25, 8, 'AUR')
e.air(47.375, 6, 'AUL')
for m, k in ((45.1875, 1), (58.6875, 13)): e.kind(m, k, 'CHR')

# 48: every short hold starts on a trace just 44 ms after
# the previous tip. Keep the real centre pickup and extend
# both routes through the stops to the final double lift.
e.clear(48.375, 48.875)
e.c.longs = [l for l in e.c.longs if not e.t(48.375) <= l.tick < e.t(48.875)]
e.slide((48.375, 5, 6), (48.40625, 0, 5), (48.625, 0, 5),
        (48.65625, 5, 6), (48.875, 5, 6), ex=True, air='AIR')
r = e.long(48, 7)
r.points += [(e.t(t), x, w, True) for t, x, w in
             ((48.53125, 5, 6), (48.625, 5, 6), (48.65625, 11, 5), (48.875, 11, 5))]
r.air = 'AIR'

# 62: both hands fan out from the same wide strike. Use
# the original side traces as the two approaches to the
# outer heads instead of asking for a second press in 44 ms.
e.clear(62, 62.03125)
for k, x, mid in ((1, 4, 0), (13, 8, 9)):
    l = e.long(62.03125, k)
    l.points[:0] = [(e.t(62), x, 4, True), (e.t(62 + 1/64), mid, 7, False)]
    l.ex = True
# 63: the last pair shares the same gold strike.
for l in e.c.longs:
    if l.tick == e.t(63.125): l.ex = True

# 3: keep both hands up from the slide releases to the next pair of
# hits.
e.line(3.5, 0, 4, 0)
e.line(3.5, 11, 4, 11)
# 5: carry the right slide release straight up to the next tap.
e.line(5.5, 12, 5.75, 12)
# 22: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(22, 9, 22.25, 11)
# 33 and 41: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((33.5, 0, 0), (33.5, 11, 12), (41.5, 0, 0), (41.5, 9, 12)):
    e.line(m, x, m+0.25, y)
# 44 and 48: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((44.875, 11), (48, 0)):
    e.line(m, x, m+0.25, x)
# 49: hold both flicks up to the next chord.
e.line(49.75, 0, 50, 4)
e.line(49.75, 9, 50, 11)
save(e, 538, 30)
