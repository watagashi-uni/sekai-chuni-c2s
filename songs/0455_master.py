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

# 3 and 7: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((3.3125, 0, 4), (7.3125, 11, 8)):
    e.line(m, x, m+0.25, y)
# 8: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(8, 4, 8.3125, 5)
# 13-16: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((13.125, 0, 0), (13.125, 11, 5), (14.125, 0, 0), (14.125, 11, 11), (15.125, 0, 0),
                (15.125, 11, 5), (16.125, 0, 0), (16.125, 11, 11)):
    e.line(m, x, m+0.125, y)
# 21 and 22: carry the paired slide releases over the gap to the two
# new heads.
for m in (21.5625, 22.0625):
    e.line(m, 0, m+0.1875, 0)
    e.line(m, 12, m+0.1875, 12)
# 33: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(33.375, 11, 33.5625, 12)
# 51: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(51.6875, 12, 51.875, 12)
save(e, 455, 28)
