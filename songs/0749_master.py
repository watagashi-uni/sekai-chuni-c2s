"""99 Glooms MASTER"""
from song import *
from draft import span, trail
e = start()
p = e.source

# 0: the left flick and the headless taper start together. Lift
# left and stay down on the right, then follow the original bend.
e.place(0, 1, 0, 8)
l = e.long(0, 8)
l.ex = True
l.points[:1] = [(0, 8, 8, True), (2, 0, 16, False)]

# 14.5: two rightward guides share a wide trace. One brush
# carries both without a new head or a jump to the left.
e.swipe(14.5, 1, 'R', head='CHR')

# 30.25, 81 and 81.5: the three guides have no lift. Follow
# the traces on the floor, keeping the opposite taps separate.
assert len(e.c.lines) == 3
e.c.lines.clear()
for m, x in ((30.25, 1), (81, 9), (81.5, 4)):
    g = next(g for g in p.longs if g.kind == 'GUIDE' and g.tick == e.t(m))
    e.cut(m, x)
    e.cut(g.last/384, 6 if m == 30.25 else x)
    if m == 30.25:
        e.slide((m, 0, 4), (m+1/16, 1.5, 4, False), (m+1/8, 3, 4),
                (m+3/16, 4, 4, False), (m+1/4, 5, 4), ex=True)
    else:
        e.slide(*((t/384, *span(a, w)) for t, a, w, _ in g.points), ex=True)

# 39.72: the slow scroll compresses three overlapping gold
# traces into the narrow tip. Start there once. Keep the outer
# guide around the original fan as an outline.
g = next(g for g in p.longs if g.tick == e.t(39.71875))
e.c.crushes.extend(trail(g))
for m, x in ((39.71875, 5), (39.8125, 6)): e.cut(m, x)
l = e.long(39.90625, 8)
l.ex = True
l.points[:0] = [(e.t(39.71875), 4, 3, True), (e.t(39.8125), 5, 3, True)]

# 43 and 45: the same hand keeps brushing back to the outside
# edge. Each guide runs from the release to the next head in
# eight ticks. Mark the return as a step, keep every bend.
for m, x in ((43, 13), (45, 1)):
    l = e.long(m, x)
    l.ex = True
    for i in range(1, 4):
        r = e.long(m + 3*i/8 + 8/384, x)
        l.points[-1] = (*l.points[-1][:3], False)
        l.points.extend(r.points)
        l.air = r.air
        e.c.longs.remove(r)

# 46.5: four traces sit on the release. Stay on those keys
# before swiping out left. Keep the free hand's real attack.
assert e.clear(46.55, 46.751, ('FLK',)) == 3
e.cut(46.75, 6)
l = e.long(46.5, 7, end=True)
l.points.extend((e.t(46.5 + i/16), 5, 6, True) for i in range(1, 5))

# 47-49: each tap brushes into a strip in 27 ms. The other
# hand flicks out from the preceding tip. Lift there after
# the brush so neither hand has to come back down at once.
for m, x, dest in ((47, 13, 8), (47.375, 1, 6), (47.75, 13, 8),
                    (48.125, 1, 6), (48.5, 13, 8), (49, 8, 13), (49.375, 1, 6)):
    n = e.note(m, x)
    l = e.long(m + 8/384, dest)
    e.c.notes.remove(n)
    l.kind, l.ex = 'SLD', True
    l.points.insert(0, (n.tick, n.cell, n.width, True))
    if m >= 49: continue
    if m == 47: e.air(m, 7, '')
    else: e.long(m, 8 if x == 1 else 6, end=True).air = ''
    end = 1 if x == 13 else 14
    e.air(m + 8/384, end, 'AUL' if end == 1 else 'AUR')
for m, key, way in ((49.1875, 11, 'L'), (49.5625, 4, 'L')):
    n = e.note(m + 4/384, key)
    n.kind, n.flick = 'FLK', way
    e.long(m + 8/384, 8 if key == 11 else 2).ex = True

# 51-62: the hand can sweep straight out and back in one
# motion while the other taps. These five start with real taps.
for m, key, ways in ((51.25, 13, 'LLLRRR'), (52, 1, 'RRRLLL'), (53.75, 13, 'LLLRRR'),
                     (60, 13, 'LLLRRR'), (61.75, 1, 'RRRLLL')):
    e.swipe(m, key, ways, head='TAP')
e.long(52.25, 8).ex = True
e.long(60.25, 6).ex = True

# 51.5, 59.5, 89-93: a sideways trace straddles the release
# and the next headless hold. Stay on the floor and move across
# at the trace. Keep each stationary span and the final lifts.
for m, x, links in ((51.5, 1, ((51.625, 5), (51.75, 1))),
                    (59.5, 13, ((59.625, 9),)), (59.75, 1, ((59.875, 6),)),
                    (88.75, 8, ((89, 6), (89.1875, 1))), (89.375, 12, ((89.5625, 6),)),
                    (91, 7, ((91.1875, 1),)), (91.375, 12, ((91.5625, 7), (91.75, 12))),
                    (92, 7, ((92.1875, 1),)), (92.375, 7, ((92.5625, 12),))):
    l = e.long(m, x)
    l.kind = 'SLD'
    for beat, key in links:
        n = e.note(beat, key, ('FLK',))
        r = e.long(beat, key)
        e.c.notes.remove(n)
        l.points[-1] = (e.t(beat)-4, *l.points[-1][1:3], False)
        l.points.extend(r.points)
        l.air = r.air
        e.c.longs.remove(r)
# Left has time to lift here and again three eighths later.
# At 93 the right hand lifts from the common tip before the
# left takes the next up.
for m in (89.375, 91.375): e.long(m, 1, end=True).air = 'AIR'
e.long(92.375, 7).air = 'AIR'

# 55 and 63: both hands trace two loops with no fresh strike.
# Carry the previous strips through them, meeting at the central
# trace. Keep the stagger between the two hands, mirrored at 63.
for m in (55, 63):
    mirror = m == 63
    e.clear(m, m + 1, ('CHR', 'FLK'))
    short = e.long(m - .75, 3 if mirror else 10)
    short.air = 'AUR' if mirror else 'AUL'
    for offset, corners in ((1, ((0, 3), (2, 0), (7, 6), (12, 0), (15, 4))),
                            (.25, ((0, 8), (3, 12), (7, 7), (11, 12), (15, 7)))):
        l = e.long(m - offset, 9 if mirror else 3)
        if l.last == e.t(m): l.points.pop()
        # Sample both straight sides at every trace. Mark the turns
        # instead of rounding each of the 16 positions separately.
        legs = Long('SLD', [(i, 12-x if mirror else x, 4, True) for i, x in corners])
        for i in range(16):
            l.points.append((e.t(m + i/16), round(legs.at(i)[0], 3), 4, any(j == i for j, _ in corners)))

# 82.5: the two guides actually swap sides at each trace,
# then shrink to a shared knot. Keep the original outgoing shakes.
for key in (0, 12):
    l = e.long(82.5, key)
    g = next(g for g in p.longs if g.tick == l.tick and g.points[0][1] == key)
    l.ex = True
    l.points = [(t, *span(x, w), True) for t, x, w, _ in g.points] + [q for q in l.points if q[0] > g.last]

# 94.75: both hands swipe away from the centre. Finish the
# toss on the outer tips instead of lifting before the rub.
for l in e.c.longs:
    if l.last == e.t(94.75): l.air = ''
e.air(94.78125, 1, 'AUL')
e.air(94.78125, 13, 'AUR')

# 2 and 73: hold both lifts up to the next chord.
for m, x, y in ((2.75, 4, 0), (2.75, 8, 8), (73, 0, 0), (73, 12, 7)):
    e.line(m, x, m+0.25, y)
# 7 and 17: carry the left flicks across the gaps to the next taps.
for m, x, y in ((7, 0, 3), (17, 3, 0)):
    e.line(m, x, m+0.25, y)
# 11: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(11, 0, 11.25, 0)
# 31 and 33: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((31, 11, 12), (33.5, 11, 9)):
    e.line(m, x, m+0.25, y)
# 49: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(49.75, 0, 50, 0)
e.line(49.75, 11, 50)
# 89, 91 and 92: sustain the flicks over the long notes on the other
# side. Land on the next slide for that hand.
for m, x in ((89.1875, 11), (91.1875, 11), (92.5625, 0)):
    e.line(m, x, m+0.1875, x)
# 89 and 91: carry the left-hand slide releases to the next taps while
# the right hand takes the long notes.
for m in (89.375, 91.375):
    e.line(m, 0, m+0.1875, 0)
# 93: both hands rise on the chord. Land the right on the slide and let
# the left finish in the air.
e.line(93.5625, 0, 93.75)
e.line(93.5625, 9, 93.75, 11)

# 54 and 62: the returning brush passes over two keys of
# the other hand's new arc. Protect both mirrored attacks.
for m, x in ((54, 3), (62, 9)): e.long(m, x).ex = True
save(e, 749, 31)
