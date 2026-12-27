"""イガク MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# m8-77: the three brief unjudged strokes spell ユ! over a
# full-width hit. Remove the stray slide on the letter and draw
# both the character and the two pieces of punctuation.
for bar in (8, 24, 32, 36, 44, 56, 69, 77):
    m = bar + .75
    e.drop(m, 3)
    for d in (-1, 1):
        for t, x, y in ((32, 2, 7.1), (8, .7, 8.7)):
            e.draw(*((m + (t+d+i%2)/384, x + (y-x)*i/10) for i in range(11)), color='YEL')
    e.draw((m + 32/384, 7.1), (m + 8/384, 5.9), color='YEL')
    e.draw((m + 16/384, 12.7), (m + 36/384, 12.7), color='YEL')
    e.draw(*((m + t/384, x) for t, x in ((4, 12.7), (8, 11.6), (12, 12.7),
                                           (8, 13.8), (4, 12.7))), color='YEL')

# m13/17/21: keep the gold attacks on the very short trace holds.
for l in e.c.longs:
    if l.tick in (e.t(13), e.t(17), e.t(21)) and l.kind == 'HLD':
        l.ex = True

# m26/28, 36/44 and 69/77: the guides leave a tail for the
# outside. Keep contact through the traces and lift on the
# genuine up and side flicks, leaving the opposite hits alone.
for bar, x, width, air in ((26, 9, .375, 'AIR'), (28, 5, .375, 'AIR'),
                           (36, 5, .25, ''), (44, 9, .25, ''),
                           (69, 1, .25, 'AUL'), (77, 13, .25, 'AUR')):
    l = e.long(bar, x)
    a, b = l.last, e.t(bar + width)
    e.clear(a/384, (b+1)/384, ('FLK',))
    e.c.crushes = [q for q in e.c.crushes if q.tick != a]
    l.kind, l.air = 'SLD', air
    l.points.extend((n.tick, *span(n.cell, n.width), n.tick == b)
                    for n in source.notes if n.trace and a < n.tick <= b)

# m29/30: the fans collapsing to the right are flashes in the
# 10000x jumps, with no heads to hit. Keep the full-width rub
# alternating and protect the two pairs that start on traces.
for l in source.longs:
    if e.t(28.9375) <= l.tick < e.t(30.5) and l.last-l.tick == 24 and not l.head:
        e.c.crushes.extend(trail(l))
for m in (29, 30):
    for i in range(4):
        e.note(m + i/8, 5).flick = 'RL'[i % 2]
    for x in (3, 12):
        e.long(m + .5, x).ex = True

# m31-32: one hand lifts at 31, the other follows the full-width
# strip. At 32.25 only one strip is left. Keep its shake through
# the one-tick gap without another lift and press.
for m in (31, 31.5, 32, 32.25):
    e.long(m + 1/384, 7).ex = True
e.long(32.25, 7, end=True).air = ''

# m38/46/71/79: one hand takes the curve, the other follows the
# overlapping strips. Mark the side changes, lifting only at the end.
for m, side in ((38, 4), (46, 12), (71, 4), (79, 12)):
    e.long(m, side, end=True).air = ''
    e.long(m + .25, 16 - side, end=True).air = ''

# m39/47/72/80: only the first block has a tap head. All its
# joins have trace ends and hidden starts. Hold through the
# scroll jumps and mark the original pulses with flat lines.
for m in (39, 47, 72, 80):
    first = e.long(m, 7)
    links = [l for l in e.c.longs if first.tick < l.tick < e.t(m+1.5)]
    assert len(links) == 9
    for l in links:
        assert l.kind == 'HLD' and l.points[0][1:3] == (0, 16)
        e.draw((l.tick/384, .5), (l.tick/384, 15.5), color='BLK')
        e.c.longs.remove(l)
    first.points[-1] = (e.t(m+1.5), 0, 16, True)

# m82: the two trace starts come straight out of the shaking
# halves. Restore the exact join and keep every turn and taper.
for m, x in ((81.75, 3), (81.875, 12)):
    stem = e.long(m, x)
    tail = e.long(82.125, x)
    stem.points[-1:] = tail.points
    e.c.longs.remove(tail)

# m57 and 67: the second half of each mirrored shape shares
# the same attack. Give the extra branch a gold head.
for l in e.c.longs:
    if l.tick in (e.t(57), e.t(67.75)) and not l.air:
        l.ex = True

# m64-65: the narrow shaker widens during the jump, then steps
# back to the centre line without a fresh strike. Preserve the
# abrupt change as well as the full-width release.
stem = e.long(64.125, 7)
end = e.long(65.125, 7)
stem.points.append((end.tick+2, 7, 2, False))
stem.points.extend(end.points[1:])
stem.air = end.air
e.c.longs.remove(end)

# m73.75: one gold hit contracts to the left in ten steps at
# about 35 ms each. Carry every width through to the right flick.
e.clear(73.75, 74)
e.cut(74, 1)
e.slide((73.75, 0, 16), *((n.tick/384, *span(n.cell, n.width), n.tick == e.t(74))
                           for n in source.notes if e.t(73.75) < n.tick <= e.t(74)
                           and n.trace), ex=True)

# m79.5: one hand lifts while the other strip is still held.
# The additional vibrating outline has neither a head nor an
# end in PJSK. Draw both edges without adding a third action.
e.drop(79.5, 7)
e.c.crushes.extend(trail(next(l for l in source.longs if l.tick == e.t(79.5))))

# 11 and 14: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((11, 12, 13), (14.25, 0, 4)):
    e.line(m, x, m+0.25, y)
# 17, 19 and 21: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((17.25, 0, 0), (19.25, 0, 4), (21.25, 12, 12)):
    e.line(m, x, m+0.25, y)
# 18 and 22: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((18.125, 12), (22.125, 0)):
    e.line(m, x, m+0.25, x)
# 33-35 and 41-43: sustain the flicks over the offbeats on the other
# side. Land on the next slide for that hand.
for m, x, y in ((33.75, 0, 0), (35.75, 0, 4), (41.75, 13, 8), (43.75, 13, 8)):
    e.line(m, x, m+0.25, y)
# 49-54: sustain the flicks over the ground notes on the other side.
# Land on the next hit for that hand.
for m, x, y in ((49.25, 5, 0), (49.75, 8, 8), (50.25, 5, 0), (51.75, 0, 0), (53.25, 8, 11),
                (53.75, 5, 0), (54.25, 8, 11)):
    e.line(m, x, m+0.25, y)
# 50 and 54: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((50.75, 8), (54.75, 5)):
    e.line(m, x, m+0.25, x)

# 32.5: the shaking right half has finished. The left takes the
# broad attack and contracts to the wall under the next letter.
e.handoff(32.5, 0, 8)

# 52.5-53: eight real starts, 88 ms apart. Enter to the right
# of the short hold. Each tip leaves eight keys for the next hand.
# The source flicks up at 53. Let the alternating slides end
# flat at full width so the last hand can simply release.
e.handoff(52.5, 9, 4)
for i in range(1, 8):
    e.handoff(52.5 + i/16, 0 if i % 2 else 5, 8)
e.long(53, 7, end=True, slack=0).air = ''
save(e, 515, 31)
