"""超ナイト・オブ・ナイツ MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# 1 and 3: split the gold attack between the two headless branches.
# Both hands keep the original curves and lift where the ends separate.
for m in (1, 3):
    e.cut(m, 7)
    for l in e.c.longs:
        if l.tick != e.t(m): continue
        t, x, w, _ = l.points[0]
        a = x if l.points[-1][1] < 8 else 8
        l.points[:1] = [(t, a, w//2, True), (t + 2, x, w, False)]
        l.ex = True

# 1-4, 13 and 49: a side brush from the outer tap moves inward
# while the other hand lifts or plays the far edge.
for m, way in ((1.875, 'R'), (2.125, 'R'), (2.375, 'R'), (3.875, 'L'),
               (4.125, 'L'), (4.375, 'L'), (13.375, 'R'), (49.5, 'R'), (49.625, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m) + 12: n.flick = way

# 9 and 51: the full tap lifts on the right. The left starts the
# narrowing curve on its half, opening back to the original width.
# Keep all the keys on the moving strip from 51 through 56.
for m in (9, 51):
    e.place(m, 12, 8, 8)
    l = e.long(m, 2)
    l.points[:1] = [(e.t(m), 0, 8, True), (e.t(m) + 2, 0, 16, False)]
    l.ex = True
# 11 and 13: a gold tap with an up trace on one side and a guide
# on the other. At 13 the moving hand reaches a curve in 39 ms.
# Run the head through the middle trace instead of striking twice.
e.cut(11, 14)
e.add('CHR', 11, 12, 4, air='AIR')
e.note(11 + 1/64, 7).flick = 'L'
e.clear(13, 13.03)
e.add('CHR', 13, 0, 5, air='AIR')
l = e.long(13.03125, 13)
l.points[:0] = [(e.t(13), 5, 6, True), (e.t(13) + 6, 8, 5, False)]
l.ex = True

# 22: keep the two shaking halves. A full tap starts the right one,
# then the right lifts from its end as the left takes the next half.
# The final gold tap is on the free right side of the left release.
e.clear(22, 22.51)
e.add('CHR', 22, 0, 8)
for m, k in ((22, 13), (22.25, 2)):
    l = e.long(m, k)
    l.ex, l.air = True, 'AIR'
e.add('CHR', 22.5, 8, 8)
# 23-25: the short runs already lift on their last strikes. At 25.5
# the right part of the full tap starts the sliding branch.
e.place(25.5, 1, 0, 12)
e.long(25.5, 14).ex = True

# 77.375: repeated left strokes with 78 ms infill need the hand
# down until the last one. Keep both hands up together at 77.875.
for m in (77.375, 77.5): e.air(m, 6, '')
# 78.75-79.5: unjudged fragments scattering after the full-width
# lift. Draw the missing flashes in the empty space at their actual
# ticks. The one longer guide is already present.
for l in source.longs:
    if e.t(78.75) < l.tick < e.t(79.5) and l.kind == 'SLD':
        e.c.crushes.extend(trail(l))

# 83-85: successive real attacks open to the right. The left fingers
# can keep the nested strips down as the right brushes the new keys.
# Lift only on the last release of the right-hand run (155 ms apart).
for m in (83.5, 84, 84.5): e.long(m, 1).ex = True
e.long(84.75, 10, end=True).air = ''
# 85.875: the outer hand lifts, the other reaches the hold through
# a trace just six ticks after the tap.
e.cut(85.875, 9)
e.cut(85.890625, 11)
l = e.long(85.90625, 14)
l.kind, l.ex = 'SLD', True
l.points[:0] = [(e.t(85.875), 7, 5, True), (e.t(85.875) + 6, 9, 6, False)]

# 86.5: a tap starts the first of two rightward sweeps. Cross the
# three missing traces on the ground. The following slide has a
# separate head on the left and an actual lift on the right at 87.
e.c.lines.clear()
e.cut(86.5, 2)
e.cut(86.75, 13)
e.slide((86.5, 0, 5), (86.5625, 3, 5, False), (86.625, 5, 6, False),
        (86.6875, 8, 5, False), (86.75, 11, 5))
# 88 and 90: the traces on the four tails are real right flicks
# much wider than the strip. Keep those rubs in the free space.
for m in (88.625, 88.875, 90.625, 90.875):
    l = next(l for l in e.c.longs if l.last == e.t(m))
    n = next(n for n in e.c.notes if n.tick == l.last and n.kind == 'FLK')
    a = sum(l.points[-1][1:3])
    n.width, n.cell = n.cell + n.width - a, a

# 91 and 92: each gold tap and its up trace are one stroke. The
# alternation widens to the full board at 78 ms per key. Restore the
# tap widths and lift only on the last accent of each run.
for m in (91, 92):
    e.clear(m, m + .75)
    for n in source.notes:
        if not n.trace and e.t(m) <= n.tick < e.t(m + .75):
            e.add('CHR', n.tick / 384, *span(n.cell, n.width))

# 94: each gold side flick launches a curve on the same keys. The
# hands alternate the lifts at its ends. At 95 and 95.5 keep the
# later double lifts, 155 ms after the preceding strikes.
for m in (94, 94.25, 94.5, 94.75):
    k = 9 if m == 94 else 6
    e.cut(m, k)
    e.long(m, k).ex = True
e.air(95.5, 6, '')

# 99: the guide just retraces three visible strokes. At 99.75
# alternating halves make the six centre hits 52 ms apart readable.
e.c.crushes = [z for z in e.c.crushes if z.tick != e.t(99)]
for i in range(6): e.place(99.75 + i/24, 6, 4 + 4*(i % 2), 4)
# 100.25: one gold tap splits into two sweeps in 16 ticks. Keep
# every original step, including both one-lane side flicks at the end.
e.clear(100.25, 100.30)
for side, air in enumerate(('AUL', 'AUR')):
    pts = []
    for i in range(9):
        t = e.t(100.25) + 2*i
        pair = sorted(span(n.cell, n.width) for n in source.notes if n.tick == t)
        if len(pair) == 1:
            x, w = pair[0]
            x, w = x + side * (w//2), w//2
        else:
            x, w = pair[side]
        pts.append((t/384, x, w, i in (0, 8)))
    e.slide(*pts, ex=True, air=air)

# 1 and 3: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((1.25, 1, None), (1.25, 11, 9), (3.25, 0, 4), (3.25, 9, None)):
    e.line(m, x, m+0.25, y)
# 22: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(22.25, 8, 22.5, 8)
# 26: carry both slide releases to the left in parallel across the
# rest.
e.line(26.75, 0, 27, 0)
e.line(26.75, 8, 27, 7)
# 40: carry the left-hand flicks to the next taps while the right hand
# takes the offbeats.
for m in (40.25, 40.75):
    e.line(m, 0, m+0.25, 0)
# 57 and 59: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((57, 0, 3), (57.25, 9, 9), (57.625, 9, 9), (59.25, 9, 9), (59.625, 9, 9)):
    e.line(m, x, m+0.25, y)
# 85: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(85.875, 0, 86.125, 0)
# 94: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(94, 0, 94.25, 4)

# 10: take the wide gold accent beside the right tip with the
# left hand. Follow its curve all the way to the left edge.
e.handoff(10, 0, 13)

# 99.1875: the right sweep reaches the wall, where the tap repeats
# its exact four keys.
e.kind(99.1875, 12, 'CHR')
save(e, 622, 33)
