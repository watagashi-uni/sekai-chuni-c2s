"""あなたの空が泣くのなら MASTER"""
from song import *
from edit import guide_points
e = start()
# m11.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# 14-15: the four traces just before the exits are the
# last wide steps of the same guides. Mark the open width
# on the beat and keep all four ticks of each final turn.
for m, x, w in ((14, 5, 6), (14.5, 5, 6), (15, 4, 8), (15.5, 3, 10)):
    l = e.long(m, 7)
    assert l.points[-2][0] == e.t(m+.25) and l.last == e.t(m+.25)+4
    e.cut(m+.25, x)
    l.points[-2] = (e.t(m+.25), x, w, True)
# The last step now stops at key 3, leaving all three keys
# of the independent tap clear.
e.place(15.75, 0, 0, 3)

# m35.75: carry the lifts across the gap to the next keys.
e.line(35.75, 0, 35.875, 0)
e.line(35.75, 9, 35.875, 5)
e.line(36.75, 0, 36.875, 1)
e.line(36.75, 5, 36.875, 7)

# m12-13: the trace before each four-tick exit is still
# on the stationary part of the strip. Light that step.
for m in (12.25, 12.75, 13.25, 13.75):
    e.cut(m, 7)
    arm = e.long(m - .25, 7)
    arm.points[-2] = (e.t(m), 7, 2, True)

# m37.25: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(37.25, 3).ex = True

# 11: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(11.25, 12, 11.5, 13)
# 23: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(23.5, 11, 23.625, 12)
# 28: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(28, 11, 28.25, 9)
# 29 and 30: alternate the slide releases, starting on the left. Leave
# the offbeats to the opposite hand.
for m, x, y in ((29, 0, 3), (30, 11, 9)):
    e.line(m, x, m+0.25, y)
# 33: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x in ((33, 5), (33.25, 9)):
    e.line(m, x, m+0.125, x)
# 36: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(36.25, 11, 36.375, 11)

# 33.625: sweep left from the centre along the four-tick guide.
# The following four alternating strikes start on the right.
e.add('FLK', 33.625 + 1/96, 3, 4, flick='L')

# 32.5: follow the two narrowing curves into the common
# centre trace. Keep only one lift on the second trace.
# Both original strips keep their visible side steps.
e.guide_up(32.5, 0, 32.75, via=(32.6875,))
right = e.long(32.5, 12, end=True)
g, = [g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(32.5) and g.points[0][1] == 12]
right.points.extend(guide_points(g, [(g.tick, 12, 4), (e.t(32.6875), 7, 2)])[1:])
e.c.crushes = [z for z in e.c.crushes if not (e.t(32.5) <= z.tick < e.t(32.75)
               and not z.interval and z.color == 'GRY')]

# 34-35 and 38-39: push both hands apart, then bring them together on
# the repeat. Both taps start their own strip and both traces stay
# visible at the original ticks.
for m, left, right, a, b in ((34, 5, 9, 3, 12), (34.5, 4, 8, 1, 11), (35, 3, 7, 0, 9),
                             (38, 3, 12, 5, 9), (38.5, 0, 9, 3, 7), (39, 3, 12, 5, 9)):
    e.lead_in(m, left, 6, a, side='L')
    e.lead_in(m, right, 6, b, side='R')
save(e, 659, 25)
