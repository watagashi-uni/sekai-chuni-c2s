"""カラフルファンデーション MASTER"""
from song import *
e = start()
e.c.lines.clear()

# 1-3 and 32: a gold tap starts each headless short hold. It is the
# gold head of that hold, not a second strike on the same keys.
for l in e.source.longs:
    if l.kind == 'HLD' and not l.head:
        for hold in [h for h in e.c.longs if h.tick == l.tick]:
            for n in [n for n in e.c.notes if (n.tick, n.cell, n.width) == hold.points[0][:3]]:
                e.c.notes.remove(n)
                hold.ex = n.kind == 'CHR'

# 4.5: ten traces across the field in 149 ms, over the left hand's
# short hold. A tap and one swipe to the left.
e.swipe(4.5, 13, 'L', head='TAP')

# 5.875: both hands hold the edges, close in on the middle hold, open
# out again and lift. Every head after the first is a trace. Each hand
# stays down on one strip, taking its half of the middle.
for m, x in ((5.875, 0), (5.875, 12), (6+13/96, 7), (6+37/96, 0), (6+37/96, 12)):
    e.drop(m, x)
e.clear(6.12, 6.38)
for a, b, c in ((0, 5, 0), (12, 8, 11)):
    e.slide((5.875, a, 4), (6+11/96, a, 4), (6+13/96, b, 3), (6+35/96, b, 3),
            (6+37/96, a, 4), (6.625, c, 5), air='AIR')

# 11-12 and 44-45: as one hand hands the strip over, a gold trace on
# each side of it flashes by within 30 ms. One brush across the strip,
# on the keys beside it. Not two taps.
for m, a, b, way in ((11.125, 0, 9, 'R'), (11.625, 0, 9, 'R'), (12.125, 0, 9, 'R'),
                     (44.625, 12, 0, 'L'), (45.125, 12, 0, 'L'), (45.625, 12, 0, 'L')):
    for t, x in ((m-1/96, a), (m+1/96, b)):
        n = e.note(t, x+2, ('CHR',))
        n.kind, n.flick, n.cell, n.width = 'FLK', way, x, 4

# 22.375: the gold trace brushes back left off the released tip.
n = e.note(22.375+1/64, 9)
n.kind, n.flick, n.cell, n.width = 'FLK', 'L', 9, 3

# 27.875 and 28.25: tap, a trace, then a trace-headed hold five keys
# on, all in 30 ms. The finger slides over and stays.
for m, x, end, y in ((27.875, 5, 27.875, 0), (28.25, 7, 28.375, 12)):
    arm = e.long(end+1/48, y)
    if m == end:
        e.cut(m, x)
        head = [(e.t(m), x, 4, True)]
    else:
        e.clear(end, end+1/48, ('FLK',))
        head = e.long(m, x).points
        e.drop(m, x)
    arm.kind = 'SLD'
    arm.points[:0] = head
# 28.875-31: three traces lead across the field from each release to
# the next strip. Swipe the way they go. The strip is reached by that
# swipe, so its head is gold.
for m, way, x in ((28.875, 'L', 0), (29+41/48, 'R', 12), (30+41/48, 'L', 0)):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick < e.t(m+1/24):
            n.flick = way
    e.long(m+1/24, x).ex = True

# 37.875: the wide right tap thins out at once and travels the whole
# field along its guide. Stay down with it, on three of its traces.
e.drop(37.875, 8)
e.slide((37.875, 8, 8), (37.875+2/384, 13, 3, False), (37.96875, 9, 3), (38.09375, 4, 3), (38.1875, 0, 3))

# 38.375: the scroll jumps at 10000x over the two guides that follow,
# so there is nothing to see or to carry. The full-width up stands alone.

# 39.25: a soft trace starts the slide and an up ends it.
arm = e.long(39.25, 4)
arm.ex, arm.air = True, 'AIR'

# 57-58: the guides run on sideways from the tip and from the side
# flicks. The hand brushes along the floor, it does not go up. The
# trace nearest the opposite strip is this hand's too.
for m, x, way in ((57.125, 12, 'L'), (57.375, 7, 'R'), (57.625, 12, 'L'),
                  (57.875, 7, 'R'), (58.125, 12, 'L')):
    if m > 57.2:
        e.air(m, x, '')
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m+1/32):
            n.flick = way
strip = e.long(56.75, 12)
for m in (57+21/32, 58+5/32):
    e.add('FLK', m, 7, 4, flick='L')
    strip.points = [(t, x, w, show and t != e.t(m)) for t, x, w, show in strip.points]

# 59.375: the third gold tap is drawn over into the trace-headed hold.
e.cut(59.375, 12)
arm = e.long(59.375+1/48, 5)
arm.kind, arm.ex = 'SLD', True
arm.points.insert(0, (e.t(59.375), 9, 7, True))

# Lifts into a rest. 1 and 3: the left hand is up while the other plays
# the next two notes. 4 and 60-62: one half of the field goes up while
# the other is held for the same beat. 56 and 65: up through the curve.
for m, x, end, y in ((1, 0, 1.5, 0), (3, 0, 3.5, 0), (4.875, 0, 5.125, 0),
                     (56.375, 6, 56.75, 12), (60.375, 0, 60.625, 0), (61.375, 8, 61.625, 8),
                     (62.375, 0, 62.625, 0), (65.375, 8, 65.75, 8)):
    e.kind(m, x, 'CHR')
    e.line(m, x, end, y)
e.long(56.75, 12).ex = True

# 6 and 31: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((6.625, 0, 0), (6.625, 11, 12), (31.875, 0, 0), (31.875, 9, 11)):
    e.line(m, x, m+0.25, y)
# 7: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(7.875, 0, 8.125, 0)
# 14, 20, 27, 48 and 69: sustain the flicks over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((14.875, 11, 11), (20.875, 11, 12), (27.875, 12, 9), (48.375, 0, 0), (69.375, 11, 11)):
    e.line(m, x, m+0.25, y)
# 22, 28, 58 and 68: carry the left-hand releases to the next hits
# while the right hand takes the long notes.
for m, x, y in ((22.875, 1, 4), (28.375, 0, 3), (58.375, 0, 0), (68.375, 0, 0)):
    e.line(m, x, m+0.25, y)
# 32 and 67: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((32.875, 3, None), (32.875, 11, 8), (67.75, 0, None), (67.75, 11, 7)):
    e.line(m, x, m+0.25, y)
save(e, 683, 29)
