"""ド屑 MASTER"""
from song import *
e = start()
e.ground()
e.flow()
# 20.6875: from the two taps in the middle a run of traces 20 ms apart
# goes out to the edge, back in along a strip whose head is a trace, out
# and in once more. Nobody lets go: one strip a hand from the tap on,
# with a step at each turn. The right one closes over the whole field.
for x in (4, 8):
    out = 0 if x == 4 else 12
    e.cut(20.6875, x)
    first, last = e.long(20.71875, out), e.long(20.84375, out)
    first.points = [(e.t(20.6875), x, 4, True)] + first.points + last.points
    first.air = last.air
    e.c.longs.remove(last)

# 49 and 50: a wide head opens into a strip to one side and a guide with
# traces to the other. One half of the head is for each hand, and the
# second arm is a strip as well, a step on every trace. It stays at the
# edge until the first hand has come back to the middle key.
e.c.lines = [l for l in e.c.lines if not e.t(49) < l.points[0][0] < e.t(50.2)]
e.clear(48.85, 49.01, ('FLK',))
e.clear(49.85, 50.01, ('FLK',))
e.cut(49.5, 0)
e.kind(50.4375, 5, 'TAP')
for m, right, last in ((48.8125, True, 3), (49.1875, False, 5), (49.8125, False, 3), (50.125, True, 5)):
    arm = e.long(m, 5)
    arm.points[:1] = [(arm.tick, 5 if right else 8, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True
    mid, side = (8, 11) if right else (3, 0)
    e.slide((m, 8 if right else 5, 3), (m+1/192, 5, 6, False), (m+1/16, mid, 5), *[(m+i/16, side, 5) for i in range(2, last+1)], ex=True)
# The first strip of 49.1875 and 50.125 is flicked up at its end: that
# hand lands on the middle key.
e.line(49.375, 11, 49.5, 5)
e.line(50.3125, 0, 50.4375, 5)

# 28-30 and 39-41: side flicks with an empty beat after them. The hand
# stays up and comes down on its next strip or tap.
for m, x, m2, y in ((28.6875, 8, 29, 12), (29.25, 12, 29.5, 7), (29.75, 0, 30, 5),
                    (39.25, 0, 39.5, 0), (39.75, 11, 40, 11), (40.25, 0, 40.5, 0), (40.75, 11, 40.9375, 8)):
    e.line(m, x, m2, y)
save(e, 455, 28)
