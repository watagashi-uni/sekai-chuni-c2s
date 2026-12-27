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

# 15 and 28: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((15.25, 0, 3), (28.75, 0, 4)):
    e.line(m, x, m+0.125, y)
# 28 and 47: bring each raised hand back on its next tap after the gap.
for m, x, y in ((28.5, 0, 0), (47.125, 1, 3), (47.375, 0, 0), (47.625, 12, 9)):
    e.line(m, x, m+0.125, y)
# 29: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(29, 12, 29.125, 12)
# 30: alternate the releases, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((30, 8, 12), (30.5, 4, 0)):
    e.line(m, x, m+0.125, y)
# 31: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(31.625, 0, 31+19/24, 0)
# 37: hold both flicks up to the next chord.
e.line(37.75, 0, 38, 0)
e.line(37.75, 9, 38, 8)

# 46.25 and 46.75: the broad arcs contract to the middle
# on the up traces. Lift on the exposed side as it opens,
# leaving the short holds and their real releases in place.
for m, x in ((46.25, 11), (46.75, 0)):
    e.kind(m, x, 'CHR')
    e.air(m, x)
save(e, 516, 30)
