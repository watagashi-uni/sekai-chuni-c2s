"""傀儡のうつつ MASTER"""
from song import *
from draft import path
e = start()
e.c.lines.clear()

# 1: traces go on along a guide from the left hand's shaking bar,
# in step with the right hand's curve. It stays down to the lift.
e.clear(1.65, 1.9, ('FLK',))
arm, steps = e.long(1, 1), (0, 3, 1, 0, 3)
g = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(1.625))
for i in range(4):
    a, b = e.t(1.625)+24*i, e.t(1.625)+24*(i+1)
    for t in (a+8, a+16):
        arm.points.append((t, round(g.at(t)[0]+(g.at(t)[0] > 1.4)*.2, 3), 3, False))
    arm.points.append((b, steps[i+1], 3, True))
arm.air = 'AIR'

# 5, 24 and 25: quick strokes off the tails. Flick only the keys
# beside each tail, the way its guide goes.
e.cut(5.7604, 2)
e.add('FLK', 5.7604, 0, 3, flick='L')
for m, way in ((24.7604, 'L'), (25.7604, 'R')):
    e.clear(m, m+1/384)
    for x in (4, 9):
        e.add('FLK', m, x, 3, flick=way)

# 11, 20-22, 27 and 36: FLKs that go across the middle, turned to
# the side their guides go.
for m, x, way in ((11.0208, 8, 'L'), (20.2656, 4, 'R'), (20.2812, 7, 'R'), (20.7656, 4, 'R'), (20.7812, 7, 'R'),
                  (22.2656, 11, 'L'), (22.2812, 8, 'L'), (22.7656, 11, 'L'), (22.7812, 8, 'L'),
                  (27.0208, 7, 'R'), (27.2083, 7, 'L'), (36.0208, 7, 'L')):
    e.note(m, x, ('FLK',)).flick = way

# 11, 21, 52 and 56: a tap pulled along a guide onto a trace-headed
# slide 0.04-0.05 s later. One press leads into it.
def lead(m, key, m2, key2):
    n, arm = e.note(m, key), e.long(m2, key2)
    e.cut(m, key)
    e.clear(m+1/384, m2, keys=(min(n.cell, arm.points[0][1]), max(n.cell+n.width, sum(arm.points[0][1:3]))))
    arm.points.insert(0, (n.tick, n.cell, n.width, True))
    arm.ex = True


lead(11.375, 13, 11.3958, 7)
lead(21, 8, 21.0312, 13)
for m, x in ((52.25, 13), (52.625, 13), (52.875, 13), (56.25, 1), (56.625, 1), (56.875, 1)):
    lead(m, x, m+1/32, 7)

# 23: beside the held middle the other hand goes out to the left,
# waits there on a trace-headed bar and crosses to the right one.
e.clear(23.01, 23.2, ('FLK',))
e.drop(23.0312, 1)
e.drop(23.2083, 13)
e.long(23, 7).ex = True
e.slide((23, 5, 4), (23.0312, 0, 4), (23.1667, 0, 4), (23.2083, 12, 4), (23.375, 12, 4), ex=True, air='AIR')

# 24-25: the flicks at the halves go straight into the slides on
# the same keys, with the other hand down as well. No lift.
for m in (24.5, 25.5):
    e.cut(m, 7)
    e.long(m, 7).ex = True

# 28-29: the free hand sweeps the whole field against the slide's
# side as it ends. Outside the tail, both ways in one direction.
for m, a, b, way in ((28.4948, (11, 5), (0, 4), 'L'), (29.4948, (0, 5), (12, 4), 'R')):
    e.clear(m, m+1/64, ('FLK',))
    e.add('FLK', m, *a, flick=way)
    e.add('FLK', m+1/96, *b, flick=way)

# 30-31: two arms from one broad head, half of it for each hand.
# The inner one is swept on past its tail: it lifts from there.
for m, halves, x, way in ((30, (0, 4), 0, 'L'), (31, (12, 8), 12, 'R')):
    arms = sorted((l for l in e.c.longs if l.tick == e.t(m)), key=lambda l: -l.last)
    for arm, y in zip(arms, halves):
        arm.points[:1] = [(arm.tick, y, 4, True), (arm.tick+3, *arm.at(arm.tick+3), False)]
        arm.ex = True
    arms[0].air = ''
    n = e.note(m+.5104, 2 if m == 30 else 13, ('FLK',))
    n.cell, n.width, n.air = x, 4, 'AU'+way

# 32, 33 and 43: a tap and a trace every 0.1 s, a hand's breadth
# further each time. The hand follows them: SLIDEs, a step on each.
# At 34 it ends on a flick while the other hand starts its slide.
for m, x, y in ((32.75, 1, 12), (33.75, 12, 1), (43.625, 14, 1)):
    e.cut(m, x)
    e.cut(m+(.3125 if m > 43 else .25), y)
e.glide(5, *((32.75+i/16, x) for i, x in enumerate((0, 3, 6, 8, 11))))
e.glide(5, *((33.75+i/16, x) for i, x in enumerate((11, 8, 5, 3, 0))), air='AUL')
e.glide(3, *((43.625+i/16, x) for i, x in enumerate((13, 11, 8, 5, 2, 0))))

# 38-40: four traces within 0.04 s out of the middle are one flick
# on the free side. At 40 the slide's own hand does it, and lifts.
for m, way in ((38, 'R'), (38.5, 'L'), (39, 'R'), (39.5, 'L')):
    e.clear(m, m+1/50, ('FLK',))
e.cut(40.0104, 3)
e.long(40, 5, end=True).air = ''
e.place(40.0208, 1, 0, 3)
e.air(40.0208, 1, 'AUL')

# 48: the golden taps are pulled out to the side in the same way.
for m, x in ((48.0729, 0), (48.2604, 12), (48.4479, 0)):
    e.add('FLK', m, x, 4)

# 57: traces a beat apart on a twisted cord, and the last one up.
# Nothing is struck anew: one SLIDE, with the cord drawn on it.
e.clear(57.6, 58.1)
e.slide((57.625, 0, 7), (57.75, 3, 7), (57.875, 5, 7), (58, 8, 7), ex=True, air='AIR')
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick >= e.t(57.625):
        e.draw(*((t/384, x+w/2) for t, x, w, _ in path(g)), color='BLK')

# 50-56: up on the flick or the end of the bar, down on the same
# hand's next tap, while the other one slides. (Not at 42, where
# the scroll stops under the flicks.)
for m, x, m2, y in ((50, 1, 50.25, 1), (54, 13, 54.25, 13),
                    (52, 13, 52.25, 13), (52.375, 13, 52.625, 13), (56, 1, 56.25, 1), (56.375, 1, 56.625, 1)):
    e.line(m, x, m2, y)

# 8 and 9: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((8.25, 0, 0), (8.75, 9, 12), (9.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 10: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(10, 0, 10.25, 0)
# 15: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(15.5, 0, 15.75, 0)
# 19: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(19, 11, 19.1875, 11)
# 57: both hands rise on the chord. Land the left on the slide and let
# the right finish in the air.
e.line(57.375, 0, 57.625, 0)
e.line(57.375, 8, 57.625)
save(e, 735, 29)
