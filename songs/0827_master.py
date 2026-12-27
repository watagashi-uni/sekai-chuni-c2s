"""まるで二重振り子のセカイ！ MASTER"""
from song import *
e = start()


def tip(a, x, w, air=''):
    """End on x+w: the strip has its own shape until two ticks before the end."""
    t, *was = a.points[-1][:3]
    a.points[-1:] = [(t - 2, *was, False), (t, x, w, True)] if was != [x, w] and a.points[-2][0] < t - 2 else [(t, x, w, True)]
    a.air = air


def lift(*at):
    for m, key, air in at: e.air(m, key, air)


# m1-3. Two strips open up from the middle to half the field each. Even steps
# keep their edges straight. Both hands lift off the end.
e.drop(1, 10)
e.drop(2, 4)
e.slide((1, 10, 2), (1.25, 10, 2), (1.5, 10, 2), (1.75, 10, 2), (2, 10, 2, False), (2.5, 9, 5), (3, 8, 8), air='AIR')
e.slide((2, 4, 2), (2.5, 2, 5), (3, 0, 8), air='AIR')

# m5, 148. One tick after the double flick there is a trace over all of it: the
# same movement. The right flick of the pair after it was thinned out.
for m in (5.0026, 148.1276): e.cut(m, 8)
lift((5.625, 12, 'AUR'), (148.75, 12, 'AUR'))

# Flicks a quarter apart on one side: the other hand takes the taps between.
lift((43, 12, 'AUR'), (43.25, 12, 'AUR'), (44, 2, 'AUL'), (44.25, 2, 'AUL'), (51, 2, 'AUL'), (51.25, 2, 'AUL'),
     (52, 12, 'AUR'), (52.25, 12, 'AUR'), (52.5, 12, 'AUR'), (81.5, 12, 'AIR'), (51.75, 8, 'AIR'), (138.125, 8, 'AIR'))
# m82-83. Left and right in turn, each hand taps after its own flick.
lift((82.75, 8, 'AUL'), (83, 8, 'AUR'), (83.25, 8, 'AUL'), (83.5, 8, 'AUR'))

# m36, 38, 105, 107. The strip comes in from the side and the other hand
# strikes it anew in the middle: the first hand has a key at its own side an
# eighth later. Each takes the half it is on.
for m, x, y in ((36.5, 8, 4), (38.125, 4, 8), (105.875, 8, 4), (107.5, 4, 8)):
    a = e.long(m, 7, end=True)
    b, = [l for l in e.c.longs if l.tick == e.t(m) and l.points[0][1:3] == (4, 8)]
    tip(a, x, 4)
    b.points = [(b.tick, y, 4, True), (b.tick + 2, 5, 6, False), *(q for q in b.points[1:] if q[0] > b.tick + 2)]

# m42.75. Both strips open to the full width: half of it for each hand, and
# both lift.
for x in (1, 9): tip(e.long(40.75, x), 0 if x < 8 else 8, 8, 'AIR')

# m45. The strips change places and come back. Drawn without the crossing it is
# the same shape, and each hand has its own flick at the end. PJSK draws a note on it.
for x, y, air in ((0, 3, 'AUL'), (8, 8, 'AUR')):
    e.drop(45.375, x)
    e.slide((45.375, x, 8), (45.4271, y, 5, False), (45.5, y, 5), (45.5729, y, 5, False), (45.625, x, 8), ex=True, air=air)
    e.cut(45.375, x)
INK = dict(color='BLK')
e.draw((45.4375, 6), (45.4609, 3), (45.4844, 6), (45.4609, 9), (45.4375, 6), **INK)
e.draw((45.4609, 9), (45.5625, 9), **INK)
e.draw((45.5625, 9), (45.5208, 11.3), (45.5, 12.7), (45.4844, 11.3), **INK)
# m47.6. And a heart.
for s in (-1, 1): e.draw(*((m, 4 + s * x) for m, x in (
    (47.6875, 0), (47.6875, 1.3), (47.7188, 2.8), (47.75, 3.6), (47.7734, 3.4), (47.7969, 2), (47.7812, .8), (47.7578, 0))), **INK)

# m53.4. Two hands press and lift. The strip under them only draws a gem.
e.drop(53.375, 8)
e.drop(53.5, 0)
e.cut(53.375, 0)
e.cut(53.625, 8)
for x in (0, 8): e.hold(53.375, 53.625, x, 8, ex=x == 0, air='AIR')
e.draw((53.4036, 5.3), (53.4036, 8), (53.4922, 14.7), (53.5, 14.7), (53.5938, 10.7), (53.5938, 8), (53.5078, 1.3), (53.5, 1.3), (53.4036, 5.3), **INK)
e.draw((53.5, 1.3), (53.5, 14.7), **INK)
e.draw((53.4297, 7), (53.5, 8), (53.5703, 9), **INK)

# m63-66. Traces lead from one strip to the next: it goes on. At m65.5 the
# other hand strikes its own.
e.follow(64.25, 4)
e.c.crushes = [z for z in e.c.crushes if z.tick != e.t(64.25)]
b = e.long(65.5, 3)
b.points[:1] = [(b.tick, 3, 4, True), (b.tick + 2, 3, 5, False)]
e.long(66.125, 3).ex = True
# m66.6-67.5. The free hand runs across the other one three times.
for m, key, way in ((66.625, 12, 'L'), (67, 2, 'R'), (67.375, 10, 'L')): e.note(m, key, ('FLK',)).flick = way

# m67.75-70.5. Two lines out to the edges and along them. There are keys under
# them for both hands: only the lift is played.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(67.75)]
e.long(67.75, 7, end=True).air = 'AIR'
for side in (-1, 1):
    e.draw((67.75, 8 + side), *((67.75 + .375 * i / 6, 8 + side * (1 + 7 * (1 - (1 - i / 6) ** 2))) for i in range(1, 7)), (70.5, 8 + 8 * side), color='YEL')

# m70.75-71.5. A flight of short holds under one hand, traces between them: one strip with square steps.
steps = ((13, 3), (11, 2), (8, 3), (5, 3), (3, 2), (0, 3))
for i, (x, w) in enumerate(steps): e.drop(70.75 + i/8, x)
points = [(70.75, 13, 3, True)]
for i, (x, w) in enumerate(steps[1:], 1): points += [(70.75 + i/8 - 1/192, *steps[i - 1], False), (70.75 + i/8, x, w, True)]
e.slide(*points, (71.5, 0, 3))

# m71.75-73.5. Hold, traces there and back, hold: the hand never leaves.
e.cut(72.125, 13)
e.carry(72.125, 13, (72.25, 13, 3))
e.carry(73.0625, 9, (73.125, 11, 2))

# m85-92. A run of taps ends in a few traces and a rest on the last key: the
# hand slides on from its last tap.
for m, key, *way in ((85.4271, 8, (85.4896, 11, 2), (85.5521, 12, 3), (85.6146, 13, 3)),
                     (87.6068, 5, (87.6432, 8, 3), (87.6823, 11, 2), (87.7188, 12, 3), (87.7812, 13, 3)),
                     (88.9141, 13, (88.9583, 11, 2), (89, 8, 3), (89.0417, 7, 2)),
                     (90.5677, 9, (90.6146, 11, 2), (90.6667, 12, 3), (90.7161, 13, 3)),
                     (91.4453, 1, (91.4948, 4, 3), (91.5417, 5, 3), (91.5911, 7, 2)),
                     (91.8333, 12, (91.8802, 9, 3), (91.9271, 8, 3), (91.974, 7, 2))):
    e.carry(m, key, *way)

# m93.6-99. Four strands of light, two from each hold, twisted round each other
# down both sides. One line for each hand, down the middle of its pair; the beads are drawn.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(93.625)]
e.kind(99.125, 8, 'CHR')
nodes = ((93.875, 94.9375, 0), (95.1875, 96.4375, 1), (96.6875, 97.6875, 2), (97.9375, 99.125, 3))
beads = (94.375, 94.625, 94.875, 95.25, 95.625, 95.875, 96.125, 96.375, 96.75, 97.125, 97.375, 97.625, 98, 98.375, 98.625, 98.875)
for side in (-1, 1):
    x = 3 if side < 0 else 11
    via = [(m, round(8 + side * (6 - i * 4/3) - 1, 2), 2, 5.0) for a, b, i in nodes for m in (a, b)]
    t = e.t(93.625)
    e.c.lines.append(Line('HLD', [(t, x, 2, 5.0, False), *((e.t(m), c, w, h, False) for m, c, w, h in via[:-1]), (e.t(99.125), 5 if side < 0 else 9, 2, 5.0, True)]))
    for m in beads:
        i = next(i for a, b, i in nodes if a < m < b)
        c = 8 + side * (6 - i * 4/3)
        for out in (-1, 1): e.draw((m - 1/16, c, 5), (m, c + out * 4/3, 5), (m + 1/16, c, 5))

# m104.6-107. Holds joined by a trace or two in 1/64 of a bar: each hand is on
# one strip with square turns, and flicks off its end.
def strip(gone, *points, tap=None, **kw):
    for m, key in gone: e.drop(m, key)
    e.slide(*points, **kw)
wide = [(q[0] / 384, *q[1:]) for q in e.long(104.625, 4).points]
e.cut(104.625, 4)
strip([(104.625, 4), (104.8906, 0)], *wide, (104.8906, 0, 5), (105.25, 0, 5), ex=True)
strip([(104.875, 12), (105.0156, 5)], (104.875, 12, 4), (105, 12, 4), (105.0156, 5, 4), (105.25, 5, 4))
wide = [(q[0] / 384, *q[1:]) for q in e.long(106.25, 12).points]
e.cut(106.25, 12)
strip([(106.25, 12), (106.5156, 11)], *wide, (106.5156, 11, 5), (106.875, 11, 5), ex=True)
strip([(106.5, 0), (106.6406, 7)], (106.5, 0, 4), (106.625, 0, 4), (106.6406, 7, 4), (106.875, 7, 4))
for m in (104.875, 104.8828, 105.0078, 106.5, 106.5078, 106.6328): e.clear(m - .003, m + .003, ('FLK',))
# m123, 124. The same from a tap.
for m, x, y in ((123.125, 7, 12), (124.125, 5, 0)):
    e.cut(m, x)
    e.drop(m + .0078, y)
    e.slide((m, x, 4), (m + 1/64, y, 4), (m + .25, y, 4))

# m110-114. Strips that shake, open to the full width and flash there while the
# scroll stops and goes. Nothing is struck after m110: both hands stay down, a
# step on every trace, and lift at the end.
e.clear(112.12, 113.13, ('FLK',))
for x in (1, 9):
    e.drop(113.125, 1)
    a = e.long(110.125, x)
    a.points = [q for q in a.points if q[0] < e.t(112.125)] + [(e.t(112.125 + i/16), x // 9 * 8, 8, True) for i in range(17)] + [(e.t(114.125), x // 9 * 8, 8, True)]
    a.air = 'AIR'

# m133. The middle strip is in two parts only to let the other one pass under
# it. One hand holds it all the way.
a, b = e.long(133.375, 12), e.long(133.6406, 4)
e.c.longs.remove(b)
a.points = [q for q in a.points if q[0] <= e.t(133.5)] + [(e.t(133.5), 4, 8, True)] + [q for q in b.points if q[0] >= e.t(133.875)]
a.points = [q for i, q in enumerate(a.points) if not i or q[0] > a.points[i-1][0]]
if not any(q[0] == e.t(133.875) for q in a.points): a.points.insert(next(i for i, q in enumerate(a.points) if q[0] > e.t(133.875)), (e.t(133.875), 4, 8, True))
a.air = b.air

# m150. Half of the key that is flicked stays down and narrows.
# m152-154. Blocks of light swing from left to right under the strips.
e.c.crushes = [z for z in e.c.crushes if not e.t(152.1) <= z.tick < e.t(154.1)]
for i in range(24):
    left, mid, right = (((4, 8/3), (20/3, 8/3), (28/3, 8/3)), ((8/3, 4), (20/3, 8/3), (28/3, 4)), ((4/3, 4), (16/3, 16/3), (32/3, 4)), ((0, 16/3), (16/3, 16/3), (32/3, 16/3)))[
        0 if i < 12 else 1 if i < 18 else 2 if i < 21 else 3]
    x, w = (left, mid, right)[i % 3]
    a, b = 152.125 + i/12, 152.125 + (i + 1)/12 - 1/128
    e.draw((a, x), (b, x), (b, x + w), (a, x + w), (a, x), color='YEL')

# A tap or a gold key right on the head of a strip is that head.
for l in e.c.longs:
    for n in [n for n in e.c.notes if n.kind in ('TAP', 'CHR') and not n.air and (n.tick, n.cell, n.width) == l.points[0][:3]]:
        e.c.notes.remove(n)
        l.ex = l.ex or n.kind == 'CHR'
e.ground()
e.flow()

# 103: keep the left hand up from the slide release to the next tap
# while the right takes the two taps.
e.line(103.125, 0, 103.5, 4)

# 126.5-128: the tips of the four fast brushes clip the near edge of
# the alternating taps. Leave all four strikes on the original keys.
for m, x in ((126.5, 3), (127, 8), (127.5, 4), (128, 7)): e.kind(m, x, 'CHR')
save(e, 827, 34)
