"""傀儡のうつつ APPEND"""
from song import *
e = start()
# 24.56-24.69: short critical long notes nobody judges, laid on the wide slide, write a sign on it: drawn in
# black on the slide (draft). 44.27-44.42, 44.77-44.92: little diamonds the same way, on the crossing slides.
# 29, 30, 31: a critical tap of no length on the snaking slide where its pieces join: PJSK's own (check.py's
# notes on a long note); the hand on the slide has its share of it, the other the rest.
# 34: a critical tap in the middle flicked up, a broad trace over 3-13 0.026 s later and two slides starting at
# the edges 0.026 s after that: both hands spread from the middle onto the slides. They cannot go up and come
# down on the slide heads 0.03 s later: no AIR on the tap; the FLK is the spreading, and the heads it sweeps
# into are ExTAPs.
e.air(34, 8, '')
for key in (2, 13): e.long(34.0312, key).ex = True
# 35: the two slides that met in the middle leap to the edges as the critical taps there are struck: check.py's
# 3 hands is that instant (each hand goes out with its slide onto its tap); then each holds its edge and its
# thumb strikes the middle keys by turns.
# 36: a critical trace over the whole field flicked up as both slides end flicking up: the hands lifting off the
# ends (AIR, draft) are that flick, not a FLK rubbed across both of them as they go.
e.cut(36, 8)
# 38.5, 39, 39.5: one hand ends a shaking slide with a flick while the other strikes a critical tap and swipes
# across towards it: FLKs (draft); the shaking is an effect, kept.
# 42.19: the left hand lets go of its slide and swipes on to the left (critical traces): FLKs (draft).
# 49-49.47: a critical tap swept right by its traces, three times: the draft makes SLIDEs of the first two (five
# traces each) and leaves the third, cut short by the full-width flick at 49.5 (three traces), as an ExTAP and
# three FLKs, the first of them going left. The same sweep: a SLIDE as well.
e.cut(49.375, 4)
for m in (49.4062, 49.4375, 49.4688): e.cut(m, 9)
e.slide((49.375, 0, 11), (49.4062, 3, 9, False), (49.4375, 5, 8, False), (49.4688, 8, 7))

# 3: sustain the central flick over the rest and land on the tap.
e.line(3.375, 5, 3.625, 5)
# 8: sustain the central flick over the rest and land on the tap.
e.line(8, 4, 8.1875, 4)
# 10: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((10.5, 7, 9), (10.75, 3, 0)):
    e.line(m, x, m+0.1875, y)
save(e, 735, 30)
