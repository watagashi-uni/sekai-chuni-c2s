"""ラビットホール MASTER"""
from song import *
from draft import span, trail

e = start()

# m2-9/46/50/81-85: tap, trace, then the first curve in just
# 43 ms. Start the strip on the tap. The traces between curves
# are inside the join; keep the relays and the two final flicks
# that keep going after the last release.
for m, x, key, count in [(2, 8, 11, 3), (3, 5, 3, 2), (4, 4, 1, 3),
                         (5, 5, 8, 1), (6, 8, 11, 3), (7, 5, 3, 2),
                         (8, 4, 1, 3), (9, 7, 9, 2), (46.5, 5, 11, 1),
                         (50.5, 5, 0, 1), (81, 5, 8, 4), (83, 5, 3, 4),
                         (85, 5, 8, 4)]:
    hit = e.note(m, x)
    l = e.long(m + 12/384, key)
    l.ex = hit.kind == 'CHR'
    l.points[:1] = [(hit.tick, hit.cell, hit.width, True), l.points[0]]
    e.c.notes.remove(hit)
    for i in range(count):
        t = m + i/4
        assert e.clear(t + 6/384, t + 7/384, ('FLK',)) == 1

# m18: the left critical tap starts the expanding strip under
# the lettering. Keep the right UP free at the entrance.
e.cut(18, 0)
l = e.long(18, 0)
l.ex = True
l.points[:1] = [(l.tick, 0, 5, True), (l.tick + 2, 0, 7, False)]

# m36/44/63/71: three wide UPs, 347 ms between lifts of the
# same hand. At m71 wait through the sixteenths before lifting.
e.air(71.4375, 5, '')
for m in (36, 44, 63, 71):
    e.air(m+.5, 7)
    e.air(m+.625, 7)

# m61/69: an UP trace exactly on each real tap is one strike.
# Keep all five hits and the original span, lifting on the
# opening accent and the last right-left (or left-right) pair.
for m in (61, 61.5, 69, 69.5):
    e.clear(m, m + .3125)
    for i in range(5):
        a = m + i/16
        n = next(n for n in e.source.notes if n.tick == e.t(a) and not n.trace)
        e.add('CHR' if n.crit else 'TAP', a, *span(n.cell, n.width),
              air='AIR' if i in (0, 3, 4) else '')

# m73/75/77: each widening flick is the judged end of a zero
# length strip, missed by the draft. The free hand takes them
# all, 347 ms apart. Leave the last held four keys clear.
for m, air in [(73, 'AUR'), (75, 'AUL'), (77, 'AUR')]:
    l = e.long(m, 5)
    # Complete each two-tick width change on the new hit.
    l.points[1:-1] = [(t - 2, x, w, v) for t, x, w, v in l.points[1:-1]]
    for i, w in enumerate((4, 8, 12, 12)):
        e.add('CHR', m+i/4, 16-w if air == 'AUR' else 0, w, air=air)

# m78/86: the central tap splits to opposite UP flicks. Let the
# two hands start side by side and fan out on the original paths.
for m in (78.75, 86.75):
    pair = sorted([l for l in e.c.longs if l.tick == e.t(m)],
                  key=lambda l: l.points[-1][1])
    for l, x in zip(pair, (5, 8)):
        l.points[:1] = [(l.tick, x, 3, True), (l.tick+2, *l.at(l.tick+2), False)]

# m79/87: the unjudged side of the tiny split goes the opposite
# way. Draw the other arc without adding a second strike.
for l in e.source.longs:
    if l.tick/384 in (79.5, 79.75, 87.5, 87.75) and not l.head and not l.end:
        e.c.crushes.extend(trail(l, color='BLK'))

# 3 and 7: carry the left flicks across the gaps to the next slides.
for m in (3.75, 7.75):
    e.line(m, 0, m+0.25, 4)
# 9: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(9.875, 0, 10.25, 5)
# 25, 79 and 87: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((25, 0, 0), (25, 11, 11), (79, 0, 0), (79, 9, 11), (87, 0, 0), (87, 9, 11)):
    e.line(m, x, m+0.25, y)

# 76.625 and 82.625: mirror the earlier triple at 74.625. Take the
# three ups left-right-left so the right hand is free for the next side
# flick.
e.air(76.75, 8)
e.air(82.75, 5)
e.air(82.875, 3)
save(e, 774, 31)
