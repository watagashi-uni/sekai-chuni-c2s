"""オールイン・ワン MASTER"""
from song import *
from draft import span
e = start()

# 4 and 78: a single real centre hit feeds a fork. Give each hand
# its own half, then pick up the original curves immediately.
e.cut(4, 6)
for t, split in ((4, 8), (78, 5)):
    for l in e.c.longs:
        if l.tick == e.t(t):
            _, x, w, _ = l.points[0]
            a, b = (x, split) if l.points[-1][1] == 0 else (split, x+w)
            l.points[:1] = [(l.tick, a, b-a, True), (l.tick + 2, x, w, False)]
            l.ex = t == 4

# 6-7: each wide tap shrinks to a trace-headed slide. Hit the second
# on the right and the next full panel on the left as the other ends.
for m, x, w, key in ((6, 0, 16, 1), (6.5, 5, 11, 8)):
    e.cut(m, 8)
    l = e.long(m + 8/384, key)
    l.points.insert(0, (e.t(m), x, w, True))
    l.ex = m == 6.5
l = e.long(7, 3)
l.points[0] = (l.tick, 0, 9, True)

# 8: small moving traces reach the right edge over 200 ms.
e.clear(8.25, 8.5)
e.glide(4, (8.25, 7), (8 + 1/3, 9), (8 + 5/12, 12))

# 9-16, 25, 27, 49, 53: true alternating strikes begin as flashes
# spanning the opposite tip. Hit the uncovered side of each panel
# and keep the original width from the very next control onward.
for a, b in ((9, 17), (25, 28.5), (49.25, 50.25), (53.25, 54.25)):
    for l in e.c.longs:
        if not e.t(a) <= l.tick < e.t(b) or l.points[0][2] < 10:
            continue
        prev = next((p for p in e.c.longs if p.last == l.tick), None)
        if prev is None:
            continue
        _, x, w, _ = l.points[0]
        _, y, v, _ = prev.points[-1]
        if l.points[1][1] < y:
            l.points[0] = (l.tick, x, y-x, True)
        else:
            l.points[0] = (l.tick, y+v, x+w-y-v, True)
for m in (9.5, 13.5):
    e.long(m, 7).ex = True
for m, x in ((11 + 11/12, 4), (15 + 11/12, 9)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'

# 17-22: follow the short slow guides on the floor. The third
# stroke continues out of the preceding right hold.
e.c.lines.clear()
l = e.long(21, 1)
l.points[:1] = [(l.tick, 0, 9, True), (l.tick + 2, 0, 16, False)]
for m, xs in ((17.25, (9, 8, 7)), (19.25, (4, 5, 7))):
    e.cut(m, xs[0])
    e.glide(3, *((m + i/12, x) for i, x in enumerate(xs)))
e.clear(21.25, 21.5, ('FLK',))
l = e.long(21.25, 10, end=True)
l.kind = 'SLD'
l.points.extend([(e.t(21+1/3), 8, 3, True), (e.t(21+5/12), 7, 2, True)])

# 24, 33-36, 45: the same-key gold strike is the missing head.
for m, key in ((24.5, 12), (24+2/3, 1), (33, 13), (33.375, 7),
               (33.75, 9), (34.125, 3), (34.5, 7), (34.75, 0),
               (35, 11), (35.5, 3), (36, 13), (36.5, 0),
               (45, 7), (45.25, 3), (45.5, 9), (45.75, 5)):
    e.cut(m, key)
    e.long(m, key).ex = True

# 26, 28: a stationary intermediate trace on a wide key needs no
# lateral rub. The first strike in 28 takes the trace below it
# with the left hand while the earlier arm is still to the right.
e.cut(28+1/6, 1)
e.drop(28.25, 3)
e.slide((28+1/6, 0, 8), (28.25, 3, 2), (28+1/3, 3, 2))
for m, key, x in ((26, 4, 3), (28, 11, 11)):
    e.cut(m + 5/12, 4)
    e.cut(m + .5, key)
    e.slide((m + 5/12, 1, 14), (m + .5, x, 2))

# 29-31: the eight short holds have trace heads; only the right-hand
# gold tap starts the repeated side sweeps. Hold the flat portions
# at their full length. Follow the final three shrinking gestures.
e.clear(29, 32)
e.c.longs = [l for l in e.c.longs if not e.t(29) <= l.tick < e.t(32)]
run = [(29, 11, 5)]
for i in range(8):
    a = 29 + i/4
    x = 11 if i%2 else 0
    run.extend([(a + 1/24, x, 5), (a + .25, x, 5)])
run.extend([(31+1/48, 0, 5), (31.25, 1, 5), (31.25+1/48, 9, 5),
            (31.5, 8, 5), (31.5+1/48, 3, 5), (31.75, 4, 8)])
e.slide(*run, ex=True)

# 37-40: the spare hand follows the zigzag through all the traces.
# Leave its sharp turns and width changes beside the existing arm.
for m in (37, 38, 39):
    e.clear(m + .25, m+1)
    e.slide(*[(n.tick/384, *span(n.cell, n.width)) for n in e.source.notes
              if e.t(m+.25) <= n.tick < e.t(m+1)])

# 48: both hands stay put through the full-width strobe. Show every
# flash in the edges but only mark the beat; lift together at 49.
e.clear(48.5, 49.125)
for x in (1, 11):
    knots = [(48.5, x, 4)]
    for i in range(1, 25):
        a, w = (x, 4) if i%2 else (0 if x == 1 else 8, 8)
        knots.append((48.5+i/48, a, w, i%6 == 0))
    e.slide(*knots, air='AIR')
for m, x in ((50.25, 0), (54.25, 13)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'

# 56: both slides themselves open and close onto the same keys as
# the directional traces. Mark those four turns without an extra rub.
e.clear(56.25, 56.75, ('FLK',))
for l in e.c.longs:
    if l.tick == e.t(56.125):
        for i in range(4):
            t = e.t(56.25 + i/8)
            l.points.append((t, 0 if l.points[0][1] == 0 else 5, 11, True))
        l.points.sort()

# 59-64: join the fan on its outgoing side of the shared trace, so
# that the hand already holding the broad panel can stay in place.
for m, x in ((59, 9), (61, 5), (63, 9)):
    l = e.long(m, 7)
    l.points[:1] = [(l.tick, x, 2, True), (l.tick+2, 5, 6, False)]
    l.ex = True

# 73, 81: one side takes the full-width up; the other starts the
# long supporting arm. 80, 93, 94 and 101 only need the gold head.
for m, x, free in ((73, 11, 0), (81, 0, 5)):
    e.cut(m, x)
    e.add('CHR', m, free, 11, air='AIR')
    e.long(m, x).ex = True
for m, x in ((80, 3), (93, 0), (94, 11), (101, 9)):
    e.cut(m, x)
    e.long(m, x).ex = True

# 88: the silent full-width layer coincides with an already held
# edge. The four independent strikes already draw this entire
# outline, including the dip. Let one of them take the trace as a step.
e.drop(88, 5)
l = e.long(86.75, 4)
l.points = [(t, x, w, v or t == e.t(88)) for t, x, w, v in l.points]

# 96: the two inner flicks run left from the right-hand tap.
for n in e.c.notes:
    if e.t(96.125) < n.tick < e.t(96.25):
        n.flick = 'L'

# The free hand's next tap is right on the edge of the sweep.
e.kind(96.25, 4, 'CHR')

# 103-104: the two fans are silent guides after the left trace.
# Keep their outlines. A single final up takes both all-lane swipes
# just three ticks apart, without holding through the empty bar.
e.clear(103, 105)
e.add('CHR', 103, 0, 8)
e.add('CHR', 104.25, 0, 16, air='AIR')

# 28 and 33: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((28.75, 11, 11), (33, 0, 3)):
    e.line(m, x, m+0.25, y)
# 41-44 and 89: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((41.375, 12, 11), (42.125, 12, 8), (43.375, 0, 1), (44.125, 0, 4), (89.25, 4, 0)):
    e.line(m, x, m+0.25, y)
# 44: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(44.75, 0, 45.125, 0)
# 65, 67 and 69: hold both flicks up to the next chord.
for m, x, y in ((65, 0, 1), (65, 8, 12), (67, 0, 1), (67, 8, 11), (69, 0, 0), (69, 8, 11)):
    e.line(m, x, m+0.5, y)
# 80: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(80, 8, 80.5, 11)
# 84: carry the paired slide releases over the gap to the two new
# heads.
e.line(84.5, 0, 85, 0)
e.line(84.5, 8, 85, 11)

# 40: both left gold hits travel outward in four ticks. The right
# hand keeps the intervening taps.
for m in (40.375, 40.625): e.add('FLK', m + 1/96, 1, 4, flick='L')
save(e, 760, 30)
