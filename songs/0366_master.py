"""NEO MASTER"""
from song import *
from draft import trail
e = start()
# The draft used air for traces on the floor. Rebuild only
# the genuine ups and carry the guided runs on the slider.
e.c.lines.clear()
e.kind(11.75, 0, 'CHR')
e.line(11.75, 0, 12.125, 0)
for m, x, y in ((47, 12, 7), (48, 0, 5), (73, 5, 11)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.375, y)

# 22: the two wide taps start the headless short holds.
# Use one head each, keeping the timed staircase of islands.
for m, x in ((22.125, 0), (22.375, 8)):
    e.cut(m, x)
    e.long(m, x).ex = True

# 30: both pairs flick right from the last tip and middle hit.
# Both slower strokes lose speed in the final panel. Follow
# them to the edge instead of asking for one more rub.
e.note(30+1/64, 1).flick = 'R'
e.clear(30.5, 30.75, ('TAP', 'CHR', 'FLK'))
e.glide(4, (30.5, 5), (30.5625, 3), (30.625, 1), (30.6875, 0))
e.cut(30.75, 7)
e.cut(31, 12)
e.glide(4, (30.75, 7), (30.8125, 9), (30.875, 11),
        (30.9375, 12), (31, 12), air='AIR')
# 34: the taper releases before the outward pair. Both lifts fit.
e.long(34, 5, end=True).air = 'AIR'

# 41-42, 49 and 89: three trace samples follow each strike.
# Move a short distance on the floor, with a visible relay on
# each straight stroke. Keep the separate pickup on the other hand.
for m, x, y, w in ((41.25, 0, 4, 3), (41.5, 8, 12, 3),
                    (41.75, 7, 3, 2), (42, 7, 11, 2),
                    (49.25, 12, 8, 3), (49.5, 0, 5, 3), (49.75, 12, 8, 3),
                    (89.25, 7, 3, 3), (89.5, 7, 12, 3), (89.75, 4, 0, 3)):
    e.cut(m, x)
    e.cut(m+.1875, y)
    mid = (x+y)//2
    e.slide((m, x, w), (m+.1875*(mid-x)/(y-x), mid, w),
            (m+.1875, y, w))
# 42: three wider critical strokes. The last panel of each
# is only one lane away and can miss on a continuous swipe.
for m, xs in ((42.25, (7, 4, 1, 0)), (42.5, (5, 8, 11, 12)),
              (42.75, (7, 4, 1, 0))):
    e.cut(m, xs[0])
    e.cut(m+.1875, xs[-1])
    e.glide(4, *((m+i/16, x) for i, x in enumerate(xs)), ex=True)

# 50-51: the two traces stop beside the partner's taps, then
# reverse. Follow the two arcs with flat pauses, not repeated
# flicks, and keep the real rightward release of the second one.
e.clear(50, 51+1/384, ('FLK',))
for m, xs in ((50, (0, 3, 5, 7, 7, 7, 5, 3)),
              (50.5, (11, 8, 6, 4, 4, 4, 6, 8, 11))):
    e.cut(m, xs[0])
    e.glide(5, *((m+i/16, x) for i, x in enumerate(xs)),
            air='AUR' if m == 50.5 else '')
# 58: each narrow run travels halfway across in five steps.
# The two edges and relay follow the same straight line.
for m, x, y in ((58.5, 13, 7), (58.75, 0, 6)):
    e.drop(m, x)
    e.slide((m, x, 3), (m+5/48, (x+y)//2, 3), (m+5/24, y, 3))

# 61 and 65: the tapering guides in the scroll effect have
# no held input. Draw the edges without adding any plates.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(61), e.t(65)):
        e.c.crushes.extend(trail(g))

# 69-72: the outer columns stay down on the same keys.
# The second centre hits lead into stationary guides with ups.
for m, b, x in ((69, 70.875, 13), (71, 71.75, 0)):
    e.cut(m, x)
    e.cut(b, x)
    e.hold(m, b, x, 3)
    e.cut(m+.375, 5)
    e.cut(m+1, 5)
    e.hold(m+.375, m+1, 5, 6, air='AIR')

# 73: one middle hit opens into two crossing curves. Give each
# arm its half of the common head, keeping both original paths.
for arm in e.c.longs:
    if arm.tick == e.t(73.5):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, 5, 6, False)]
        arm.ex = True

# 77 and 85: the outside strike, trace and trace-headed note
# are one outward return per hand. Start at the real strike;
# the entry to the old curve becomes the visible turn.
for m, x, y in ((77.25, 12, 9), (77.5, 0, 3), (77.75, 12, 9),
                (85, 0, 1), (85.25, 11, 8), (85.5, 0, 4)):
    a = e.note(m, x)
    e.cut(m, x)
    e.cut(m+1/64, y)
    arm = e.long(m+1/32, 8 if m == 85.5 else 6)
    arm.kind = 'SLD'
    arm.ex = True
    arm.points.insert(0, (a.tick, a.cell, a.width, True))

# 13, 17 and 31: alternate the slide releases, starting on the right.
# Leave the offbeats to the opposite hand.
for m, x, y in ((13.75, 12, 8), (17.75, 0, 4), (31, 12, 12)):
    e.line(m, x, m+0.25, y)
# 31 and 35: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((31.25, 0), (31.5, 12), (31.75, 0), (35, 11)):
    e.line(m, x, m+0.25, x)
# 35, 39 and 43: alternate the slide releases, starting on the left.
# Leave the offbeats to the opposite hand.
for m, x in ((35.75, 0), (39.75, 11), (43.75, 0)):
    e.line(m, x, m+0.25, x)
# 52: open out from the paired releases to the next chord.
e.line(52.75, 5, 53, 0)
e.line(52.75, 8, 53, 11)
# 54, 56 and 94: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((54.5, 0, 5), (56.5, 11, 8), (94.5, 0, 5)):
    e.line(m, x, m+0.375, y)
save(e, 366, 29)
