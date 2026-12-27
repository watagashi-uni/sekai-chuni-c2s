"""ワンダーラスト MASTER"""
from song import *
from draft import trail
e = start()
p = e.source

# 4.34-5.5: the two strips flash on the same keys during the
# speed jump. Hold through the blanks, marking the four traces
# instead of rubbing twice and striking two more heads.
assert e.clear(4.5, 4.65, ('FLK',)) == 4
for x in (4, 9):
    l = e.long(4.46875, x, end=True)
    r = e.long(4.65625, x)
    l.points += [(e.t(m), x, 3, True) for m in (4.53125, 4.59375)] + r.points
    l.air = r.air
    e.c.longs.remove(r)

# 9.125: the left strip is now full width. The other hand's
# zigzag is a guide over it. Draw both sides without new strikes.
e.c.crushes.extend(trail(next(g for g in p.longs if g.kind == 'GUIDE' and g.tick == e.t(9.125))))

# 26/30: the gold taps start the narrow holds. At 36-38 the
# alternating flashes have the same pickup. At 49/55/61 a centre
# tap covers both the old tip and the start of the opposite arc.
# Let the free half take the attack. At 65-69 the centre taps
# start the shorter branches of the turning slide. Their outer
# keys remain clear of the middle. The earlier taps at 64.375
# and 65.125 stay on top of the uninterrupted path. At 75-77
# each tap starts the stationary strip that its traces lie on.
for m, x in ((26.625, 3), (30.625, 11), (36.625, 11), (37.125, 0),
             (37.625, 9), (38.125, 0), (49.375, 6), (55.375, 9), (61.375, 6),
             (65.875, 7), (66.625, 7), (67.375, 7), (68.125, 7), (68.875, 7),
             (75.625, 1), (76.125, 10), (76.625, 1)):
    hit = e.note(m, x)
    l = e.long(m, x)
    e.c.notes.remove(hit)
    l.ex = True
    if 65 < m < 69:
        l.points[:1] = [(l.tick, hit.cell, hit.width, True), (l.tick + 2, 5, 6, False)]

# m49/55/61: one curve now passes the centre uninterrupted.
# Keep the real tap on its two free keys beside the relay.
for m, x in [(49.375, 5), (55.375, 9), (61.375, 5)]:
    e.add('CHR', m, x, 2)

# 38.625: both traces are inside the keys already held. Close the
# left strip on its trace and keep the right hit down for 12 ticks.
e.cut(38.65625, 1)
e.cut(38.65625, 13)
e.cut(38.625, 9)
e.long(38.625, 1, end=True).points.append((e.t(38.65625), 0, 4, True))
e.hold(38.625, 38.65625, 8, 8, ex=True)

# 69-71: PJSK changes colour between the flashing blocks and
# the unjudged rails at either edge. No new attacks during 16x
# or 10000x scroll. Keep the full pulse pattern, mark the edge
# rails on it and lift only on the real final up.
strip = e.long(63.625, 1)
for l in list(e.c.longs):
    if not e.t(69.875) <= l.tick < e.t(71.625): continue
    if l.kind == 'HLD':
        x = l.points[0][1] + 2
        e.draw((l.tick/384, x), (l.last/384, x), color='YEL')
    else:
        strip.points += l.points
        strip.air = l.air
    e.c.longs.remove(l)
# 71.625: an up and two mirrored waveforms through an empty break.
# Keep the arm up to the end of the drawing, clear of the next hits.
e.line(71.625, 7, 75.375)

# 98.5 and 99-100: the short guides cross the floor. New gold
# hits alternate hands every quarter, so keep the separate swipes.
for n in e.c.notes:
    if e.t(99.625) < n.tick < e.t(100.625) and n.kind == 'FLK':
        n.flick = 'L' if (n.tick - e.t(99.625)) // 96 % 2 == 0 else 'R'

# 101.125: eight up traces alternate with plain full-width ones.
# Hold the left half through the last plain trace. The right hand
# lifts once, with plates on the six inner ups. End on the last up
# without a plate in front of the next left hit.
assert e.clear(101.125, 101.625, ('FLK',)) == 8
e.hold(101.125, 101.59375, 0, 8, ex=True)
e.add('CHR', 101.125, 8, 8)
e.line(101.125, 10, 101.5625)
e.plates(*((101.125 + i/16, 8, 8, 5) for i in range(1, 7)))
# The two stationary guides end in actual ups, one per hand.
for m, x in ((101.75, 0), (102.125, 11)):
    e.cut(m, x)
    e.cut(m + .125, x)
    e.hold(m, m + .125, x, 5, ex=True, air='AIR')

# 106/114/122: the two arms share one critical head, preserving
# the shakes on the returning arms and their separate lifts.
for l in e.c.longs:
    if l.tick in (e.t(106.625), e.t(114.625), e.t(122.625)): l.ex = True
# 110/118: both hands swipe inward. At 98.5 and 123.125 the
# critical trace heads out. Each follows the previous key by
# 32 ms, too soon for a second press.
for m in (110.90625, 118.90625): e.note(m, 5).flick = 'R'
for m, k, way in ((98.53125, 1, 'L'), (110.90625, 9, 'L'),
                  (118.90625, 9, 'L'), (123.15625, 13, 'R')):
    n = e.note(m, k)
    n.kind, n.flick = 'FLK', way
e.long(123.15625, 1).ex = True

# 124.875: keep the left hand down as the last strip opens to
# full width under the frozen scroll. The right hand lifts on
# its own tap. The closing mirrored guides remain only a drawing.
e.drop(124.875, 1)
e.drop(124.9375, 7)
e.slide((124.875, 0, 9), (124.9375 - 2/384, 0, 9, False),
        (124.9375, 0, 16), (125.375, 0, 16))

# 22: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((22.375, 11, 8), (22.625, 0, 3)):
    e.line(m, x, m+0.25, y)
# 23, 91 and 92: alternate the slide releases, starting on the right.
# Leave the offbeats to the opposite hand.
for m, x, y in ((23.625, 11, 8), (91.625, 0, 3), (92.625, 11, 8)):
    e.line(m, x, m+0.25, y)
# 43 and 94: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((43.875, 11), (94, 0)):
    e.line(m, x, m+0.25, x)
# 102: carry the right hold release straight up to the next tap.
e.line(102.25, 11, 102.5, 11)
# 102: carry the right flick straight up to the next slide.
e.line(102.875, 8, 103.125, 8)
save(e, 711, 31)
