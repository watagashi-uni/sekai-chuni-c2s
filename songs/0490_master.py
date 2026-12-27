"""ルーマー MASTER"""
from song import *
e = start()
from draft import path
e.ground()
e.flow()
late = 1/48
def swipe(m, way, *cells):
    """A FLK in the direction of travel for each trace (key[, new cell, width])."""
    for key, *new in cells:
        n = e.note(m, key)
        n.kind, n.flick, n.air = 'FLK', way, None
        if new: n.cell, n.width = new

# 1-4: grace pairs, two critical traces 36 ms apart. The draft makes the
# two-cell ones taps. One swipe each, the way the pair goes.
for m, xs, way in ((1, (3, 0), 'L'), (1.75, (11, 13), 'R'), (2, (5, 3), 'L'), (2.5, (11, 13), 'R'), (2.625, (5, 3), 'L'), (2.75, (9, 12), 'R'),
                   (2.875, (4, 1), 'L'), (3, (8, 11, 13), 'R'), (3.75, (4, 7), 'R'), (3.75, (11, 13), 'R'), (4, (3, 0), 'L'), (4, (9, 7), 'L'),
                   (11.5, (3, 5), 'R')):
    for i, x in enumerate(xs): swipe(m+i*late, way, (x,))
# 4.5: a cell or so to the left every 1/8. Even width.
arm = e.long(4.5, 4)
arm.points = [(e.t(4.5+i/8), x, 3, True) for i, x in enumerate((4, 3, 1, 0))]

# 5-7, 23-67: a strip ends and 36 ms later a trace lies two lanes back or
# on: the hand flicks off the glass. Point it from the tail to the trace,
# and keep only the cells beside the tail.
for m, way, *cells in ((5.5, 'R', (11,)), (6.5, 'L', (3,)), (7.5, 'L', (8,)), (22, 'R', (9, 11, 3)), (26, 'L', (3, 2, 3)),
                       (23.5, 'R', (3, 4, 3), (9, 11, 2)), (59.5, 'R', (3, 4, 3), (9, 11, 2)), (27.5, 'L', (3, 3, 2), (9, 9, 3)), (55.5, 'L', (3, 3, 2), (9, 9, 3)),
                       (35.5, 'L', (0, 0, 3)), (35.5, 'R', (12, 13, 3)), (36.5, 'R', (12, 13, 3)), (37.5, 'R', (9,)), (38.5, 'R', (3,), (9,)), (39.5, 'L', (4,)),
                       (40.5, 'L', (4,), (11,)), (41.5, 'R', (3,)), (42.5, 'R', (3,), (9,)), (43.5, 'L', (11,)), (44.5, 'L', (4,), (11,)),
                       (67.5, 'L', (0, 0, 3), (7, 7, 2))):
    swipe(m+late, way, *cells)
# 13.5-16.5: the same off the wide gold key in the middle. At 16.5 the
# right hand comes off its hold.
for m, way, *cells in ((13.5, 'L', (3,)), (14.5, 'R', (9,)), (15.5, 'R', (9,)), (16.5, 'L', (3,), (9, 9, 3))): swipe(m+late, way, *cells)

# 9.5 and 10.5: here the trace comes first and the strip starts with one.
# The hand lands and slides over: one strip.
for m, x, y in ((9.5, 3, 5), (10.5, 10, 8)):
    e.clear(m, m+.01, ('FLK',))
    arm = e.long(m+late, y)
    arm.points.insert(0, (e.t(m), x, 3, True))
    arm.ex = True

# 14.5 and 18.5: a hold runs on along a short guide into a strip whose
# head is a trace: the hand stays down. At 18.5 the other hand strikes
# beside it and leaves the same way.
for m, x, y in ((14, 0, 3), (17.875, 4, 1)):
    hold = e.long(m, x)
    rest = e.long(hold.last/384+late, y)
    hold.kind, hold.air = 'SLD', rest.air
    hold.points += rest.points
    e.c.longs.remove(rest)
e.cut(18.5, 8)
arm = e.long(18.5+late, 11)
arm.points.insert(0, (e.t(18.5), 8, 4, True))
arm.ex = True

# 22 and 26: one hand's strip comes back to the middle as the other hand
# starts beside it. The tip stays a cell away from the new head.
for m, x, edge in ((21.5, 5, 9), (25.5, 5, 7)):
    arm = e.long(m, x)
    for i, (t, a, w, show) in enumerate(arm.points):
        if not e.t(m+.375) < t <= e.t(m+.5): continue
        lo, hi = (max(a, edge), a+w) if edge == 9 else (a, min(a+w, edge))
        arm.points[i] = (t, round(lo, 2), round(hi-lo, 2), show)

# 41.75 and 43.75: two strips leave one wide key. Half of it for each hand.
for m, key in ((41.75, 8), (43.75, 0)):
    e.cut(m, key)
    arms = sorted((l for l in e.c.longs if l.tick == e.t(m)), key=lambda l: l.points[-1][1])
    assert len(arms) == 2
    for x, arm in zip((key, key+4), arms):
        arm.points[:1] = [(arm.tick, x, 4, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 51.75: from a gold key the hand walks right along the guide, a trace
# every 54 ms, and opens its strip to the full field. A guide keeps it
# there for one more beat: hold on.
arm = e.long(51.75, 0)
arm.points = [(e.t(51.75), 0, 5, True), (e.t(51.84375), 4, 5, True), (e.t(51.9375), 8, 5, True), (e.t(52), 11, 5, True)] + [q for q in arm.points if q[0] > e.t(52)]
if arm.last == e.t(52): arm.points += e.long(52, 11).points[1:]; e.drop(52, 11)
arm.points.append((e.t(52.625), 0, 16, True))
arm.ex = True

# 61, 61.5, 63 and 63.5: both hands swing in and out. A strip or a gold
# key leads along a guide, 107 ms with a trace half way, into the next
# strip, which starts with a trace. Nobody lifts between: one hand goes in
# and out, the other one out, in and out again, the first strikes once more
# and closes in the middle with a flick. Every second one is mirrored.
for m, flip in ((61, False), (61.5, True), (63, True), (63.5, False)):
    c = lambda x: 12-x if flip else x
    e.cut(m+1/8, c(0))
    e.cut(m+5/16, c(7))
    ticks = {e.t(m+k/32) for k in (5, 6, 11, 12)}
    e.c.notes = [n for n in e.c.notes if n.tick not in ticks]
    e.long(m, c(12)).points.append((e.t(m+3/16), c(12), 4, True))
    arm = e.long(m+3/16, c(5))
    arm.points = [(e.t(m+1/8), c(0), 4, True), *arm.points, (e.t(m+3/8), c(5), 4, True)]
    arm.ex = True
    e.long(m+3/8, c(12)).points.insert(0, (e.t(m+5/16), c(7), 4, True))

# 65.5: as at 33.75 the wave has a mirrored one across it, with neither
# head nor end, and gold traces where they cross. The draft only draws
# its outline. The free hand joins in, with a step on each trace, a
# cell off the other strip's points where they meet.
wave = next(l for l in e.source.longs if l.tick == e.t(65.5) and not l.head and l.kind == 'SLD')
cross = {65.5: (5, 5), 65.75: (6, 6), 66: (5, 5), 66.25: (4, 6), 66.5: (5, 5)}
cross = {e.t(m): q for m, q in cross.items()}
e.c.longs.append(Long('SLD', [(t, *cross[t], True) if t in cross else (t, a, w, False) for t, a, w, _ in path(wave)], ex=True))
# The outlines of all these guides go.
e.c.crushes = []

# Lifts into a rest, matching places alike. 14.25 and 16.25: the free hand
# goes up over the other one's hold and strikes the gold key. 24.5 and
# 28.5, 47.125: both hands up, down in turn on the next run. 53.5 and
# 57.5: up from the strip and down on the first wide key.
for m, x, m2, y in ((14.25, 5, 14.5, 5), (16.25, 5, 16.5, 5), (24.5, 0, 24.75, 5), (24.5, 11, 24.8125, 8), (28.5, 11, 28.75, 8), (28.5, 0, 28.8125, 5),
                    (47.125, 12, 47.5, 8), (47.125, 0, 47.5625, 4), (53.5, 0, 53.75, 3), (57.5, 12, 57.75, 3)):
    e.line(m, x, m2, y)
    t, _, _, h, action = e.c.lines[-1].points[-1]
    e.c.lines[-1].points[-1] = (t, *e.any(m2, y)[1:3], h, action)

# 17: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(17.875, 12, 18.125, 8)
save(e, 490, 28)
