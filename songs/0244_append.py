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
# m22.5 and 44.5: the tap extends three keys to the right of
# the approaching strip. Hit those keys beside its relay and keep
# the separate outside gold accents. Continue on the original arc.
for m in (22.5, 44.5):
    n = e.note(m, 5)
    n.cell, n.width = 9, 3
    l = e.long(m, 8)
    l.points[:1] = [(l.tick, 4, 5, True), (l.tick + 8, 7, 5, False)]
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

# 5 and 6: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x, y in ((5+23/24, 12, 9), (6+23/24, 0, 4)):
    e.line(m, x, m+1/6, y)
# 24, 41 and 42: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((24.5, 0, None), (24.5, 11, 8), (41, 0, None), (41, 11, 8), (42.75, 0, 3),
                (42.75, 8, None)):
    e.line(m, x, m+0.125, y)
# 25: hold both lifts up to the next chord.
e.line(25.5, 0, 25.75, 0)
e.line(25.5, 11, 25.75, 11)
# 52: open out from the paired slide releases to the next chord.
e.line(52.75, 4, 52.875, 0)
e.line(52.75, 8, 52.875, 12)
save(e, 244, 29)
