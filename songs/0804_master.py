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

# m45/49: remove the loose traces before placing the same
# contacts on the two continuous paths below.
for m in (45, 49):
    for dt in (1/8, 1/4):
        e.clear(m+dt+4/384, m+dt+5/384, ('CHR',))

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

# 4, 18, 38 and 39: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((4.75, 11, 9), (18, 8, 8), (18.25, 0, 4), (38.25, 0, 3), (39, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 20: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(20.25, 0, 20.5, 0)
# 25 and 36: carry the left-hand slide releases to the next hits while
# the right hand takes the long notes.
for m, x, y in ((25.75, 0, 1), (36.75, 0, 5)):
    e.line(m, x, m+0.25, y)
# 28: hold both slide releases up to the next chord.
e.line(28, 0, 28.25, 0)
e.line(28, 9, 28.25, 8)
# 31, 33 and 38: carry the left-hand flicks to the next hits while the
# right hand takes the offbeats.
for m in (31.75, 33.75, 38.75):
    e.line(m, 0, m+0.25, 0)
# 38: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(38, 8, 38.1875, 8)
# 39: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(39.25, 0, 39.5, 0)
# 72: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((72, 0, 0), (72.375, 8, 12)):
    e.line(m, x, m+0.1875, y)

# 53: the first two rightward guides end on a trace, the third
# enters a strip. Leave the slide on the left intact.
e.add('FLK', 53 + 1/96, 12, 4, flick='R')
e.add('FLK', 53 + 76/384, 9, 6, flick='R')

# 45 and 49: only the opening pair has real taps. The hands move
# together along the six guides with two stops and three turns each.
# One hand lifts as the other follows the long arc. At 53.375 the
# last guide enters the right strip.
for m, steps in ((45, ((0, 5, 5, 12), (5, 12, 0, 7), (0, 7, 5, 11))),
                 (49, ((5, 12, 0, 7), (0, 7, 5, 12), (5, 12, 0, 5)))):
    for i, (left, right, a, b) in enumerate(steps):
        e.lead_in(m+i/8, left, 8, a, side='L', tail=i>0)
        e.lead_in(m+i/8, right, 8, b, side='R', tail=i>0)
e.lead_in(53.375, 5, 8, 11)
save(e, 804, 31)
