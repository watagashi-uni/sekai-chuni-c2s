"""花に風 MASTER"""
from song import *
e = start()
from draft import path
e.ground()
e.flow()
D = 1/64

# 9-15, 43: a pair of taps with a trace on the outside of each, 0.03 s
# on. Both hands brush outwards; the draft struck the gold right one.
for m in (9, 9.375, 11, 11.375, 13, 13.375, 15, 15.375, 43.375):
    n = e.note(m+D, 12)
    n.kind, n.flick = 'FLK', 'R'

# 21: the hand goes on from the arc along the guide, over one trace, to
# the hold at the side, whose head is a trace as well.
e.c.crushes = [p for p in e.c.crushes if not e.t(21.3) < p.tick < e.t(21.6)]
e.carry(21.375, 5, (21.4375, 3, 4), (21.5, 0, 4))

# 22: four guides in the two strips are the folds of a curtain.
for g in e.source.longs:
    if g.kind == 'GUIDE' and abs(g.tick-e.t(22.5)) <= 1:
        e.draw(*((t/384, x+w/2) for t, x, w, _ in path(g)), color='BLK')

# 26: from the end of the arc in the middle both hands spread over a
# trace, 0.02 s apart, into the strips at the sides.
e.clear(26.26, 26.27)
e.carry(26.25, 5, (26+9/32, 11, 5))
arm = e.long(26+9/32, 0)
arm.points.insert(0, (e.t(26.25+D), 3, 4, True))
arm.ex = True

# 30, 65 and 66: a trace one lane on from the tail, three quarters on
# its keys: the hand lying there takes it.
for m in (30, 30.25, 30.5, 65.625, 66.125, 66.625):
    e.clear(m+D, m+D+1/384)

# 34, 59, 63: one two lanes on is a brush out of the tail, over the
# keys beside it, the way the hand goes.
for m, x, w, way in ((34, 9, 3, 'L'), (34.25, 4, 3, 'R'), (34.5, 9, 3, 'L'),
                     (59, 11, 2, 'R'), (59.25, 3, 2, 'L'), (59.5, 11, 2, 'R'),
                     (63, 4, 3, 'R'), (63.25, 9, 3, 'L'), (63.5, 4, 3, 'R')):
    e.clear(m+D, m+D+1/384)
    e.add('FLK', m+D, x, w, flick=way)

# 39 and 68: three wide keys flicked left, right, left in turn, 0.2 s
# apart: hand by hand, so all three lift, and the last one stays up
# over the empty bar.
e.air(39, 7, 'AUL')
e.air(39.125, 7, 'AUR')
e.air(68, 7, 'AUR')
e.air(68.125, 7, 'AUL')
e.line(39.25, 7, 40, 5)
e.line(68.25, 7, 69, 7)
e.long(40, 5).ex = e.long(69, 7).ex = True

# 41 and 42: the gold key beside the held one reaches over it. Only the
# keys next to the hold, for the free hand, as at 40.
e.add('CHR', 41.375, 4, 4)
e.add('CHR', 42.375, 8, 3)

# 46: two guides from the edges meet in the middle, one from a tap and
# one from the end of a hold.
left, right = e.long(46.75, 0), e.long(46.5, 13)
right.kind = 'SLD'
right.points += [(t, 16-x-w, w, v) for t, x, w, v in left.points[1:]]

# 70: after the tap and after the hold the hand brushes in towards the
# middle, two traces 0.02 s apart. Off the tail only beside it.
e.note(70.5+D, 11).flick = e.note(70.5+2*D, 9).flick = 'L'
e.clear(70.75+D, 70.75+2*D+1/384)
e.add('FLK', 70.75+2*D, 4, 3, flick='R')

# 72: the tap runs over two traces to the edge, waits there and goes
# back across. The right hand is up meanwhile, lands on the second strip
# and flicks up off its end.
e.clear(72.375+D, 72.375+D+1/384)
e.carry(72.375, 5, (72.40625, 0, 4))
e.line(72.375, 12, 72.625, 5)
e.long(73, 13, end=True).air = 'AIR'

# Both hands up and down again on the next pair, nothing in between.
e.kind(59.75, 8, 'CHR')
for m, x, y, a, b in ((59.75, 0, 8, 0, 8), (61.25, 0, 9, 0, 8), (61.75, 0, 8, 0, 9)):
    e.line(m, x, m+.25, a)
    e.line(m, y, m+.25, b)
e.long(60, 0).ex = e.long(60, 8).ex = e.long(62, 8).ex = True

# 2: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(2, 5, 2.375, 3)
# 24, 30 and 32: carry the paired lifts over the gap to the two new
# heads.
for m, x, y in ((24.25, 3, 4), (24.25, 8, 11), (30.75, 0, 0), (30.75, 11, 12), (32.25, 3, 0),
                (32.25, 8, 7)):
    e.line(m, x, m+0.25, y)
# 56: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(56, 9, 56.25, 12)
# 56: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(56.5, 3, 56.75, 0)

# 28.375 and 57.375: strike the original wide key at the
# start of each silent arc. Keep the separate right tap at 28.
e.taper(28.375, 5)
e.taper(57.375, 8)
save(e, 537, 28)
