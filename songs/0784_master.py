"""オブソミート MASTER"""
from song import *
from draft import bend
e = start()

# 5-8: one side stays on its own panel up to the paired ups.
# No need to rub while the other hand is playing the second tap.
for m in (5, 5.25, 6, 6.25, 7, 7.25, 8, 8.25):
    x = 8 if int(m)%2 else 0
    e.cut(m, x)
    e.cut(m + .125, x)
    e.hold(m, m + .125, x, 8, air='AIR')

# 10 and 12: the far tap feeds an inward guide, then a real new
# centre strike feeds the return. Use opposite halves of the six-key
# centre so the short gap and the second strike stay legible.
for m, side in ((10, 11), (12, 0)):
    a, b = e.long(m, side), e.long(m+.1875, 7)
    for l, start, end in ((a, (side, 5), (8 if side else 5, 3)),
                          (b, (5 if side else 8, 3), (side, 5))):
        g = next(g for g in e.source.longs if g.tick == l.tick and g.kind == 'GUIDE')
        first, last = (l.tick, *start), (l.last, *end)
        l.points = [(*first, True), *bend(first, last, g), (*last, True)]
    b.ex = True
    e.kind(m + .375, side, 'CHR')
# 16: the previous moving tip brushes this tap 95 ms later.
e.kind(16.125, 4, 'CHR')

# 25-27: the free hand crosses the sustained curve and carries on
# through the trace head. On each return the left tip is already
# resting at the start of the next gradual sweep.
e.clear(25.5, 26.51)
e.clear(27.125, 27.51)
a = e.long(26, 12)
a.points[:1] = [(e.t(25.5+i/8), x, 4, True) for i, x in enumerate((1, 4, 7, 9, 12))]
for m, l in ((26, e.long(25, 12)), (27, a)):
    l.points.extend((e.t(m+i/8), x, 5, True) for i, x in enumerate((3, 5, 8, 11), 1))

# 34 and 44: one real centre tap splits. Both arms take a side,
# then resume the original two curves.
for l in e.c.longs:
    if l.tick in (e.t(34.375), e.t(44.75)):
        x = 5 if l.points[1][1] < 5 else 8
        l.points[:1] = [(l.tick, x, 3, True), (l.tick+2, 5, 6, False)]

# 41-42: the three real taps each supply the next arm. Start in
# the space beside the finishing hand and retain the full outline.
for m, x in ((41.375, 4), (41.875, 8), (42.375, 4)):
    e.cut(m, x)
    l = e.long(m, x)
    l.points[:1] = [(l.tick, x, 4, True), (l.tick+2, 4, 8, False)]
    l.ex = True

# 45: eight equal-spaced, closely overlapping traces on a single
# diagonal. Cross the held slide on the floor, lifting at the end.
e.c.lines.clear()
e.clear(45.5, 45.8)
e.slide((45.5, 11, 5), (45.625, 5, 6), (45.75, 0, 5), ex=True, air='AUL')

# 47, 49, 51: each full-width gold tap is the attack of one short
# headless strip. Keep the alternating holds at their original length.
for m, x in ((47+1/6, 9), (47+1/3, 1), (49+1/6, 1), (49+1/3, 9),
             (51, 9), (51+1/6, 1), (51+1/3, 9)):
    e.cut(m, x)
    e.long(m, x).ex = True
# 49: the two wide upswipes can be taken by alternate hands.
e.note(49.75, 1).air = 'AIR'

# 50: a single flashing centre strip under two real presses, then
# paired upward traces. Split its changing width down the middle.
for m in (50, 50.5):
    e.clear(m, m+.26)
    l = e.long(m, 7)
    e.c.longs.remove(l)
    for x in (0, 8):
        pts = [(l.tick, x, 8, True)]
        for t, a, w, v in l.points[1:-1]:
            pts.append((t, a if not x else 8, 8-a, v))
        pts.append((l.last, x, 8, True))
        e.c.longs.append(Long('SLD', pts, air='AIR', ex=x == (0 if m == 50 else 8)))

# 54, 56, 58-59 and 62: each outer strike travels through one
# trace into a trace head. The opposite hand is free to swipe the other way.
for m, x, w, key, via, vw in (
        *((a+d, x, 5, k, v, 4) for a in (54, 62)
          for d, x, k, v in ((0, 0, 5, 3), (.25, 11, 7, 9),
                             (.5, 0, 5, 3), (.875, 11, 7, 9))),
        (56.5, 5, 6, 11, 8, 5), (58.375, 7, 4, 4, 5, 4),
        (58.875, 5, 4, 8, 7, 4), (59.375, 7, 4, 4, 5, 4)):
    e.cut(m, x)
    l = e.long(m+8/384, key)
    l.kind = 'SLD'
    l.points[:0] = [(e.t(m), x, w, True), (e.t(m)+4, via, vw, False)]
    l.ex = True

# 66-67: the wide panel's supporting arm continues, but each of
# the three real hits is by the free hand at the outgoing edge.
for m, x in ((66.375, 4), (66.75, 8), (67.375, 4)):
    n = e.note(m, x)
    n.cell, n.width, n.kind = x, 4, 'CHR'

# 31 and 56: the returning trace arm stops, then a true strike
# launches the next stroke from the other half of the middle panel.
for m in (31, 56):
    a = e.long(m+.25+8/384, 10)
    g = next(g for g in e.source.longs if g.tick == a.tick and g.kind == 'SLD')
    turn = (e.t(m)+124, 12, 4)
    end = (a.last, 5, 3)
    a.points = [p for p in a.points if p[0] < turn[0]] + [
        (*turn, False), *bend(turn, end, g), (*end, True)]
    b = e.long(m+.5, 7)
    b.points[0] = (b.tick, 8, 3, True)
    b.ex = True

# 52: the six all-lane holds are separate 95 ms strokes. Keep
# alternating the leading edge even at the widest part so each
# new attack remains distinct from the release of the other hand.
for i in range(9, 16):
    l = e.long(52+i/16, 7)
    l.points = [(t, 0 if i%2 else 2, 14, v) for t, x, w, v in l.points]

# 67: the held arm is still moving when the other hand lands.
e.kind(67.125, 6, 'CHR')

# 29: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(29, 11, 29.25, 11)
# 29 and 37: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((29.5, 11), (37.25, 0)):
    e.line(m, x, m+0.25, x)
# 31: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(31.875, 11, 32.125, 11)
# 45: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(45, 11, 45.5, 11)
# 50: carry the paired slide releases over the gap to the two new
# heads.
e.line(50.25, 0, 50.5, 0)
e.line(50.25, 8, 50.5, 8)
# 50: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.line(50.75, 0, 51)
e.line(50.75, 8, 51, 8)
# 51: sustain the central slide release over the rest and land on the
# tap.
e.line(51.5, 0, 51.75, 0)
# 56: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(56.875, 11, 57.125, 11)
save(e, 784, 30)
