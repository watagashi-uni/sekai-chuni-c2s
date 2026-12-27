"""ロウワー APPEND"""
from song import *
e = start()
# 15.4583-15.7083, 28.0833-28.2083, 51.4583-51.7083, 53.4583-53.7083, 55.4583-55.7083: flicks up 1/12
# apart with taps between, the hands taking turns. The draft gives a note to a hand by the side of the
# field it is on and kept only the later of two it took for one hand; but the hand that strikes the tap
# 1/24 after the later flick (or the slide after it) cannot have lifted there: the two flicks are the
# two hands', each with its AIR at least 0.25 s from its next. The dropped AIRs come back.
for m, key in ((15 + 7/12, 12), (28 + 1/12, 10), (51 + 7/12, 11), (53 + 7/12, 5), (55 + 7/12, 11)):
    e.air(m, key, 'AIR')
# 25-32: a short hold on one side and a slide beside it that bends onto that hold's end, every 1/4 the
# other side, with a tap 1/8 between: PJSK's own. hands.py finds 27.5 and 31.5 tight (a hand leaping
# 5 keys in 0.05 s): the slide bends into the other hand's hold, which covers it from there on.
# 32.25-33, 36.25-37: a slide that jumps across with a flick on the jump: the FLK is passed by the holding
# hand on its way (draft).
# 41-43, 45-47: one slide sweeping the whole field and back with holds in it; the critical flick up where
# it narrows is the leaving hand's FLK (draft).
# 44.2083: two critical taps, each with traces running left from it: both swipe left. The draft's FLK
# on 5-11 points right (the side of the field it is on).
e.note(44 + 88 / 384, 7).flick = 'L'
# 56-57: four critical holds in the middle, each going on from the last with a step aside (5-9, 7-11,
# 5-9, 7-11) and a critical TAP on each step: one slide (the draft joins them), but the draft's has
# lost the steps and zigzags across each quarter. As PJSK draws it: straight, a 2-tick step at each
# join (with its node), the TAPs on them staying.
l = e.long(56, 6)
pts = [(e.t(56), 5, 4, True)]
for m, cell in ((56.25, 7), (56.5, 5), (56.75, 7)):
    pts += [(e.t(m) - 2, pts[-1][1], 4, False), (e.t(m), cell, 4, True)]
l.points = pts + [(e.t(57), 7, 4, True)]

# 34 and 35: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((34+23/24, 0), (35+11/24, 11)):
    e.line(m, x, m+1/6, x)

# 57: the stepped centre strip ends with the right lift.
# Begin the long sweep on the open left of the new attack.
e.handoff(57, 0, 7)
save(e, 187, 30)
