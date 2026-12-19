"""正解 MASTER"""
from song import *
from draft import trail

e = start()

# m2: the opening guide ends in an UP while the left hand
# takes the first short hold. Let the right hand lift there.
e.cut(2, 6)
e.add('CHR', 2, 5, 11, air='AIR')

# m5/71: four alternating widths pulse around the tap. All
# cover the tap's own keys; follow the stationary guide once.
for m, x in [(5.5, 11), (5.6875, 7), (5.875, 3),
             (71.5, 1), (71.6875, 5), (71.875, 9)]:
    hit = e.note(m, x)
    e.cut(m, x)
    e.clear(m, m+25/384, ('FLK',))
    e.hold(m, m+1/16, hit.cell, hit.width)

# m9/13/75: the little eye has no judged arms. The gold tap
# and the trace at the end are on the same two centre keys.
for m in (9.75, 13.75, 75.875):
    e.cut(m, 7)
    for _ in range(2):
        l = e.long(m, 7)
        e.c.crushes.extend(trail(l, color='YEL'))
        e.c.longs.remove(l)
    e.hold(m, m+.125, 7, 2, ex=True)

# m26-27: the hand crossing the hold follows a string of guides.
# No lift at 26.75. Keep both sharp changes of direction and
# the stationary hold underneath until the two hands open out.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(26.75)]
e.c.crushes = [z for z in e.c.crushes if z.tick != e.t(26.25)]
e.clear(26.375, 27.5)
cross = e.long(26, 1)
e.glide(3, (26.25, 13), (26.375, 11), (26.5, 8), (26.625, 5),
        (26.75, 3), (27, 11), (27.125, 8), (27.25, 5))
cross.points.extend(e.c.longs.pop().points[1:])

# m27.5: the left tap joins the held right hand. The broad and
# narrow traces fit on their guides, so stay down through both
# pulses and lift together at 28.
e.drop(25.75, 8)
e.clear(27.5, 28+1/384)
for x in (1, 12): e.drop(27.6875, x)
for m, x, edge, end in [(27.5, 5, 1, 0), (25.75, 8, 12, 9)]:
    points = [(27.5, x, 3), (27.5625, x, 3), (27.6875, edge, 3),
              (27.75, edge, 3), (27.875, x, 3), (27.9375, x, 3), (28, end, 7)]
    if m < 27.5: points.insert(0, (m, x, 3))
    e.slide(*points, air='AIR')

# m34-36: the short swipes leave their holds sideways. At
# 36.75 the long left strip opens all the way across the right
# arc. Let the right hand carry on and the left lift off its half.
e.note(34.5, 6).flick = 'L'
e.cut(36.75, 0)
left = e.long(34, 0)
right = e.long(36.5, 12)
t = e.t(36.75)
j = next(i for i, q in enumerate(left.points) if q[0] == t)
right.points.extend(left.points[j+2:])
right.air = left.air
left.points[j:] = [(t-2, 0, 16, False), (t, 0, 8, True)]
left.air = 'AIR'

# m45/49: the traces between two pairs of short holds are
# already reached by the fingers moving onto the next pair.
# Keep each real hold, with a gold pickup, and both closing arcs.
for m in (45, 49):
    for dt in (1/8, 1/4):
        e.clear(m+dt+4/384, m+dt+5/384, ('CHR',))
    for l in e.c.longs:
        if e.t(m) < l.tick <= e.t(m+.25)+8:
            l.ex = True

# m50: each diagonal swipe runs towards the middle.
e.note(50.5+1/48, 6).flick = 'R'
e.note(50.75+1/48, 8).flick = 'L'

# m57: one hand remains on the centre strip. The other swipes
# across in 65 ms, back and out again. The middle trace is
# already a step on the held strip.
e.swipe(57.125, 12, 'L')
for n in e.c.notes:
    if e.t(57.25) <= n.tick < e.t(57.25)+8 and n.kind == 'FLK': n.flick = 'R'

# m62/66: the tap is the head of the flashing, expanding strip.
# The short tap-to-trace gestures at its side are outward flicks.
for m, x, way in [(62, 0, 'L'), (66, 13, 'R')]:
    e.cut(m, 7)
    e.long(m, 7).ex = True
    n = e.note(m+.5+4/384, x)
    n.kind, n.flick = 'FLK', way

# m75: the double UPs are only 194 ms apart. Lift on alternate
# pairs, leaving time to get back for the wide closing trill.
for x in (0, 12): e.air(75.125, x)

save(e, 804, 31)
