"""お気に召すまま APPEND"""
from song import *
e = start()
# 16-16.25: a full-width slide narrows to 4-12 and a guide goes on narrowing it to the middle, where a
# trace is flicked up. The draft lets go at 16.125, draws the guide as two trails and puts a FLK on the
# trace: a rub where PJSK lifts. The hand is carried on along the guide: the slide goes on to the trace's
# keys and lifts there (AIR).
l = e.long(16, 0)
l.points = [l.points[0], (*l.points[-1][:3], False), (e.t(16.25), 7, 2, True)]
l.air = 'AIR'
e.cut(16.25, 7)
e.c.crushes = [z for z in e.c.crushes if z.tick != e.t(16.125)]
# 37-37.375: two slides ring out to either edge and back (an effect, kept) and end together on 4-12 under a
# critical trace flicked up: both hands lift there. AIR on both ends, not a FLK on top of them.
e.cut(37.375, 4)
for l in e.c.longs:
    if l.last == e.t(37.375) and l.points[-1][1:3] == (4, 8): l.air = 'AIR'
# 40, 48: a tap from which two headless slides split to either side: the TAP and both heads at one place,
# struck once with both hands (draft).
# 13.375, 33.25-35.25, 38.375: keys struck over a held slide; 43-43.37: slides from the edges sweep into
# the two held in the middle: PJSK's own (check.py's notes on long notes there).
# 47: the slide at 4-8 ends where PJSK doesn't judge it, on a critical trace of the same keys: that is its
# end, not a key to strike again.
e.cut(47, 5)
# 52.5-54, 55.75-56.25, 59.75-60.5: slides that glitch wide and narrow: effects, kept as PJSK draws them.
# 64-64.25: the last two notes are traces in the middle joined by a straight guide, the second flicked up
# (then the scroll leaps away). The draft makes an AIR line from the first that comes down on the second:
# the song would end on a landing where PJSK ends on the flick up. A short hold from the first, an ExTAP
# (a trace), lifted at its end.
e.c.lines = [x for x in e.c.lines if x.points[0][0] != e.t(64)]
e.cut(64, 7); e.cut(64.25, 7)
e.hold(64, 64.25, 7, 2, ex=True, air='AIR')

# 10 and 22: carry the left-hand flicks to the next hits while the
# right hand takes the offbeats.
for m, x, y in ((10.25, 0, 4), (22, 3, 4)):
    e.line(m, x, m+0.1875, y)
# 14-19: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x in ((14.875, 0), (15.375, 11), (18.375, 11), (18.875, 0), (19.375, 11)):
    e.line(m, x, m+0.25, x)
# 29 and 30: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((29, 3), (30, 8)):
    e.line(m, x, m+0.25, x)
# 39 and 47: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m in (39.375, 47.375):
    e.line(m, 0, m+0.25)
    e.line(m, 9, m+0.25, 11)
# 41 and 49: carry the left-hand flicks to the next slides while the
# right hand takes the long notes.
for m in (41, 49):
    e.line(m, 0, m+0.1875, 0)
save(e, 106, 30)
