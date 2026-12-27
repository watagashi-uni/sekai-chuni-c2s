"""空想フォレスト MASTER"""
from song import *
from draft import path, trail
e = start()
e.c.crushes.clear()

# 1-14: every long strip is entered from the middle, and its
# head is a trace like the ones before it. One touch: start in
# the middle and slide out into the strip.
for m, x, y, w in ((1, 8, 7, 6), (3, 0, 3, 6), (5.0625, 0, 3, 5), (6, 11, 8, 5),
                   (11, 8, 7, 6), (13, 0, 3, 5), (14, 11, 8, 5)):
    e.clear(m-1/16, m, ('FLK',))
    arm = e.long(m, x)
    arm.points[:0] = [(arm.tick-24, 5, 6, True), (arm.tick-12, y, w, False)]
    arm.ex = True

# 8: the arc runs out into two flicks to the edge, and the hand
# goes up from the last. 11 and 14: the small gold flashes go on
# to the left from the hit before them.
e.long(8+11/12, 8, end=True).air = ''
e.note(9, 13).air = 'AUR'
for m, x in ((11+57/64, 3), (14.9375, 3)):
    n = e.note(m, x)
    n.kind, n.flick = 'FLK', 'L'

# 23: the finger stays on the gold hit through the flash.
e.cut(23.25, 4)
e.cut(23.28125, 1)
e.drop(23.3125, 4)
e.slide((23.25, 4, 4), (23.28125, 1, 6, False), (23.3125, 4, 4), (23.5, 4, 4), ex=True)

# 32, 59 and 63: two arms from one head, a half of it each. At
# 59 and 60 the free hand joins the wide strip on the side that
# it leaves by.
def halves(m, x, *way):
    arms = sorted((l for l in e.c.longs if abs(l.tick - e.t(m)) <= 1), key=lambda l: l.at(l.tick+12)[0] + l.at(l.tick+12)[1]/2)
    assert len(arms) == len(way)
    for arm, (y, w) in zip(arms, way):
        arm.points[:1] = [(arm.tick, y, w, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True


halves(32, 5, (5, 3), (8, 3))
for m in (59, 63.625):
    e.cut(m, 5)
halves(59, 5, (5, 3), (8, 3))
l, r = (l for l in e.c.longs if l.tick == e.t(63.625))
for arm, y in ((l, 5), (r, 8)) if l.points[-1][1] < r.points[-1][1] else ((r, 5), (l, 8)):
    arm.points[0] = (arm.tick, y, 3, True)
    arm.points.insert(1, (arm.tick+2, 5, 6, False))
    arm.ex = True
halves(59.5, 4, (4, 4))
halves(60, 4, (8, 4))

# 32: the two wide hits have a flash with an up flick on them.
e.clear(32.8, 32.9, ('CHR', 'FLK'))
for x, w in ((0, 7), (9, 7)): e.add('CHR', 32.875, x, w, air='AIR')

# 39: the gold flashes are one slow slide in to the middle.
e.clear(39.24, 39.45, ('CHR',))
e.slide((39.25, 0, 5), (39.4375, 4, 5), ex=True)

# 46: both hands start at the edge and are drawn into the middle
# strip, first the left one, then the right one. Neither head in
# the middle is struck. The left one flicks back out.
e.cut(46.625, 0)
e.cut(46+41/64, 3)
arm = e.long(46+21/32, 5)
arm.points[:0] = [(arm.tick-12, 0, 5, True)]
arm.ex = True
e.place(46+57/64, 3, 3, 2)
e.cut(46+29/32, 11)
e.cut(46+59/64, 8)
arm = e.long(46.9375, 5)
arm.points[:0] = [(arm.tick-12, 11, 5, True)]
arm.ex = True

# 48: the up flick is the wide hold's own release.
e.clear(48.25, 48.26, ('FLK',))
e.long(48, 0).air = 'AIR'

# 49: a quick flick after the hit, towards the other hand.
for m in (49, 49.25):
    n = e.note(m+1/64, 3)
    n.kind, n.flick = 'FLK', 'R'

# 50 and 58: the strip that nobody judges the end of goes on to
# the edge under the same hand. The other hand lifts there.
for m, x in ((50.375, 0), (58.375, 11)):
    e.clear(m+1/384, m+1/32, ('FLK',))
    arm = e.long(m-.25, x)
    tail = e.long(m+4/384, x)
    e.c.longs.remove(tail)
    t = e.t(m)
    # Not on the other tip: the reader would splice the two.
    arm.points[-1] = (t, 5 if x == 0 else 5.1, 5.9, False)
    arm.points += [(t+8, x, 5, True)] + [p for p in tail.points if p[0] > t+8]

# 51-52 and 60: flick out of the crossing. The first flash lies
# half on the tails.
for m, side in ((51.25, 'L'), (51.75, 'R'), (52.25, 'LR'), (60.25, 'LR')):
    for way in side: e.place(m+4/384, 3 if way == 'L' else 12, 3 if way == 'L' else 11, 2)

# 62: two more ups off the floor after the release. The left
# hand makes the last one while the right one starts its slide.
e.note(62.625, 3).flick = 'L'
e.note(62.75, 0).air = 'AIR'

# 73-78: the ways out to the edges, left and right by turns.
# The guides that thin out along them, and the wave behind the
# last note, are all that is left to see. Draw the inner edge
# of each strip and the whole wave.
for a, b, way in ((73, 73.07, 'R'), (74.93, 75.01, 'L'), (77, 77.07, 'L'), (77.93, 78.01, 'R')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(a) <= n.tick <= e.t(b): n.flick = way
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick >= e.t(73):
        if g.ex: e.c.crushes += trail(g)
        else: e.draw(*((t/384, x if g.points[-1][1] > 8 else x+w) for t, x, w, _ in path(g) if t >= g.tick+24))

# 24, 38, 54 and 60: hands that stay up over a rest. A
# line ends no wider than the key that it comes down on.
for m, x, m2, y in ((24.75, 0, 25, 0), (24.75, 9, 25, 12), (38.875, 0, 39.25, 0),
                    (54.75, 0, 55, 0), (54.75, 12, 55, 12), (60.75, 3, 61, 3), (60.75, 8, 61, 9)):
    e.line(m, x, m2, y)
    tip, (t, cell, w) = e.c.lines[-1].points, e.any(m2, y)[:3]
    if tip[-1][1] < cell or sum(tip[-1][1:3]) > cell + w: tip[-1] = (t, cell, w, *tip[-1][3:])

# 21: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(21, 11, 21.25, 11)
# 24 and 29: carry the left-hand slide releases to the next taps while
# the right hand takes the offbeats.
for m in (24.375, 29.25):
    e.line(m, 0, m+0.25, 4)
# 25-27 and 65-67: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((25.25, 3, 0), (27.25, 8, 12), (65.25, 1, 0), (65.75, 3, 0), (67.25, 9, 11)):
    e.line(m, x, m+0.25, y)
# 25 and 27: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((25.75, 3, 0), (27.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 29 and 30: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((29.75, 11, 12), (30.25, 0, 0)):
    e.line(m, x, m+0.375, y)
# 30, 31 and 33: carry the right-hand flicks to the next hits while the
# left hand takes the offbeats.
for m, x, y in ((30.75, 11, 11), (31.75, 12, 8), (33.625, 11, 12)):
    e.line(m, x, m+0.25, y)

# 66.375: the gold hit after the left lift sweeps two keys to
# the right, leaving the next left strike independent.
e.add('FLK', 66.375 + 1/96, 9, 4, flick='R')

# 53 and 61: one hand stays on the middle strip. The other follows
# the opening tap along the guides across the field, once at 53.5 and
# twice at 61.875 and 62.25. Keep the two final releases.
e.lead_in(53, 11, 8, 0)
e.lead_in(53.5, 0, 8, 8, tail=True)
e.lead_in(61.5, 0, 8, 8)
e.lead_in(61.875, 11, 8, 0, tail=True)
e.lead_in(62.25, 0, 8, 8, tail=True)
save(e, 753, 29)
