"""あちこちデートさん MASTER"""
from song import *

e = start()

# m1-4: the left hand can rest on the edge through all sixteen
# traces, almost nine seconds, while the right moves freely.
e.clear(1, 5, ('FLK',), keys=(0, 3))
e.hold(1, 4.75, 0, 3, ex=True)

# m2/8: sustain the lifts on the held tips. In m8 the other
# hand rises as well, then they land on separate keys.
e.line(2.75, 8, 3)
e.kind(8.75, 11, 'CHR')
e.line(8.75, 0, 9, 0)
e.line(8.75, 11, 9, 8)

# m16: the three short strokes all head right. The fourth
# sweeps off the shaking slide; keep its first narrow trace
# in the stroke instead of tapping again.
for n in e.c.notes:
    if n.tick//384 == 16 and n.kind == 'FLK':
        n.flick = 'R'
n = e.note(16.75 + 1/48, 11)
n.kind, n.flick = 'FLK', 'R'

# m17/19/20: catch the swiping hand on the short gold holds.
# m19 moves right. The slower answer in m20 goes left.
for m, way in ((17, 'R'), (19, 'R'), (20, 'L')):
    for l in e.c.longs:
        if l.tick//384 == m and l.tick % 96 == 12:
            l.ex = True
    for n in e.c.notes:
        if n.tick//384 == m and n.kind == 'FLK':
            n.flick = way

# m19/20: reach the leading edge of the two-cell traces with
# the same swipe even when using three neighbouring cells.
e.place(19 + 33/64, 3, 3, 3)
e.place(20 + 17/64, 11, 10, 3)

# m20.75: at the slowdown the last pair of brushes takes
# 93 ms to move less than three cells. Skimming into a new
# hold can miss even its gold head. Start each strip on the
# actual tap, mark the original hold head and stay there.
e.clear(20.75, 20.8)
for x, w, end in ((3, 2, 0), (8, 3, 5)):
    e.drop(20.78125, end)
    e.slide((20.75, x, w), (20.78125, end, 3), (21, end, 3))

# m25/39: two headless paths open out of the same critical
# tap. Each pair shares the gold head and keeps its two lifts.
for m, x in ((25, 11), (39.25, 7)):
    e.cut(m, x)
    for l in e.c.longs:
        if l.tick == e.t(m):
            l.ex = True

# m44-45: the hand leaving to one side lifts while the other
# strikes on the opposite side. The four headless strips all
# started in the middle in the draft, masking this exchange.
# Start each on its actual gold tap, then return to the common
# centre and retain the source's flashes and directional tips.
for m, x in ((44, 0), (44.5, 8), (45, 3), (45.5, 8)):
    l = e.long(m, 6)
    n = e.note(m, x)
    l.points[:1] = [(n.tick, n.cell, n.width, True), (n.tick + 12, 4, 8, False)]
    l.ex = True
    e.cut(m, x)

save(e, 516, 30)
