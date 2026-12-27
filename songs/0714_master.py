"""フロイライン＝オジョウサマ MASTER"""
from song import *
from draft import bend, path
e = start()

# 13 and 54: each outside tap sends two traces back in the
# opposite direction. Keep the separate one-motion swipes.
for m, way in ((13.375, 'L'), (54.125, 'R')):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m + 1/32) and n.kind == 'FLK': n.flick = way

# 33-34 and 57-58: four successive side flicks against four
# taps in the other hand. Leave both rows; lift on the last.

# 35 and 49: the guide crosses an actual slide. Nothing flicks
# on the guide. Keep the other hand's original path clear of
# stray steps and follow each crossing from its own gold trace.
assert len(e.c.lines) == 5
e.c.lines.clear()
for m, x, start in ((35.125, 1, 35.375), (49.25, 12, 49.375)):
    original = next(g for g in e.source.longs if g.tick == e.t(m) and g.kind == 'SLD')
    e.long(m, x).points = path(original)
    e.clear(start, start + .625 + 1/384)
e.slide((35.375, 7, 9), (35.5, 5.5, 9, False), (35.625, 4, 9),
        (35.75, 8/3, 9, False), (35.875, 4/3, 9, False), (36, 0, 9), ex=True)
e.glide(3, *((49.375 + i/8, x) for i, x in enumerate((0, 2, 5, 8, 11, 13))), ex=True)

# 50.75: four ups spread out together, followed by a rest.
# One lift, plates on the inner two ups and an action on the last.
e.kind(50.75, 6, 'CHR')
assert e.clear(50.875, 51.125 + 1/384) == 3
e.line(50.75, 6, 51.125)
e.c.lines[-1].points[-1] = (e.t(51.125), 0, 16, 5, True)
e.plates((50.875, 3, 10, 5), (51, 1, 14, 5))

# 63-65 and 67-69: one up starts each phrase, then the right
# hand follows the unbroken strip of plain traces. The gold left
# taps are independent. Keep the pause and the eased return at 64.625.
e.clear(63.125, 65 + 1/384, keys=(5, 16))
e.glide(3, (63.125, 5), (63.25, 8), (63.5, 12), (63.625, 9), (63.75, 7),
        (63.875, 9), (64.125, 7), (64.25, 9), (64.375, 12), (64.625, 12), ex=True)
l = e.long(63.125, 7)
g = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(64.375))
tip = (e.t(65), 7, 3)
l.points.extend(bend(l.points[-1][:3], tip, g))
l.points.append((*tip, True))
e.clear(67.125, 68.625 + 1/384, keys=(6, 16))
e.glide(3, (67.125, 13), (67.25, 11), (67.5, 8), (67.625, 11), (67.75, 13),
        (68, 11), (68.125, 8), (68.375, 10), (68.5, 8), (68.625, 10), ex=True)

# 80: each new slide takes over the incoming swipe 25 ms after
# a real tap. The other hand still brushes out to the side.
for m, x in ((80.125, 6), (80.375, 8), (80.625, 6)):
    e.long(m + 8/384, x).ex = True

# 87.25: the first trace extends three keys past the left release.
# Keep the three outward steps on the exposed part of each trace.
e.clear(87.25, 87.3, ('FLK',))
for i, (x, w) in enumerate(((8, 3), (10, 3), (12, 4)), 1):
    e.add('FLK', 87.25 + i/128, x, w, flick='R')

# 91-92: three quick sweeps from a release to the opposite hold.
# Keep the flicks, protecting each hold from early contact.
for m, x, way in ((91.125, 12, 'R'), (91.625, 1, 'L'), (92.125, 12, 'R')):
    for n in e.c.notes:
        if e.t(m) < n.tick < e.t(m + 1/16) and n.kind == 'FLK': n.flick = way
    e.long(m + 1/16, x).ex = True
# m84.25: keep the tap behind the passing diagonal gold.
# The sliding hand crosses its keys just before the attack.
e.kind(84.25, 7, 'CHR')

# 3, 23 and 96: hold both lifts up to the next chord.
for m, x, y in ((3.125, 0, 0), (3.125, 11, 7), (23.5, 3, 0), (23.5, 8, 7), (96.375, 0, 0),
                (96.375, 8, 5)):
    e.line(m, x, m+0.25, y)
# 10 and 103: hold both flicks up to the next chord.
for m, x, y in ((10.125, 0, 0), (10.125, 8, 8), (103.125, 0, 0), (103.125, 8, 11)):
    e.line(m, x, m+0.375, y)
# 18 and 101: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((18.75, 8, 12), (101.125, 0, 0)):
    e.line(m, x, m+0.25, y)
# 75, 104 and 105: bring each raised hand back on its next tap after
# the gap.
for m, x, y in ((75.875, 8, 11), (104.125, 8, 11), (105.125, 4, 4)):
    e.line(m, x, m+0.25, y)
# 79: open out from the paired slide releases to the next chord.
e.line(79, 3, 79.5, 0)
e.line(79, 8, 79.5, 11)
# 85: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(85.25, 4, 85.5, 0)

# 2: split the two centre ups between hands. At 9.75, 24.75 and 102.75
# let the two wide side flicks answer each other 150 ms apart.
for m, x, way in ((2, 4, 'AIR'), (9.75, 0, 'AUR'), (24.75, 0, 'AUL'), (102.75, 0, 'AUR')):
    e.air(m, x, way)
save(e, 714, 31)
