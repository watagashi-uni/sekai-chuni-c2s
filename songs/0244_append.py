"""Awake Now APPEND"""
from song import *
e = start()
# 0-2, 12-16, 46-47.5: slides that swell, shake and swap sides (effects, kept as PJSK draws them),
# with traces flicked sideways on them: the hand holding the slide rubs it, FLKs (draft).
# 7.5: a plain TAP at 0-2.7 with a guide to 8-10.7 a 1/8 later and three traces along it, while the
# other hand lifts off the middle slide. The draft makes an AIR line of it, but the hand starts on a
# plain tap and is carried along the floor over the traces, not lifted: one SLIDE along the guide,
# ending on the last trace (as 0127 26.25).
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(7.5)]
e.cut(7.5, 1); e.cut(7.625, 9)
e.slide((7.5, 0, 3), (7.625, 8, 3))
# 22.5, 44.5: the critical slide held from 22.25 ends on 4-9 under a plain TAP 4-12 that is the head
# of the next slide (headless in PJSK): the TAP is that head, as wide as the tap and narrowing to the
# slide at once; the hand is on its keys already, an ExTAP (as 0671).
for m in (22.5, 44.5):
    e.cut(m, 5)
    l = e.long(m, 8); t = l.points[0][0]
    l.points[0:1] = [(t, 4, 8, True), (t + 8, 7, 5, False)]
    l.ex = True
# 31.25-31.958: three TAPs each with a guide that stays on its keys for a 1/8 and two traces on it:
# the finger stays down along the guide. A HOLD each from the TAP to the last trace, not a TAP and
# two FLKs rubbed in place.
for m, cell, w in ((31.25, 11, 2), (31.5, 8, 3), (31.75, 5, 3)):
    e.cut(m, cell)
    e.cut(m + 1/12, cell); e.cut(m + 5/24, cell)
    e.hold(m, m + 5/24, cell, w)
# 33: a critical tap on the long slide that has no head of its own: the tap is its head, an ExTAP.
e.cut(33, 8); e.long(33, 8).ex = True
# 33-40: one slide held under all of it, widening to the whole field; the keys struck on it, the
# heads starting on it at 35-36.75 and the black strokes of PJSK's crossing decorations are PJSK's
# own (check.py's notes on a long note): whichever hand strikes, the other keeps holding.
# 37.25-39.75: traces flicked up on the slide the left hand holds: it cannot lift, so it rubs (FLKs).
save(e, 244, 29)
