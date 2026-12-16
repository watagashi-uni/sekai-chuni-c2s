"""初音ミクの激唱 APPEND"""
from song import *
e = start()


def straight(l, m, m2):
    """Takes away the points of a long note strictly between m and m2: there it shakes."""
    l.points = [p for p in l.points if not e.t(m) < p[0] < e.t(m2)]


def hold(l, end=None):
    """A long note that stays in one place as a HOLD, from its head to its end (or to measure `end`)."""
    t, cell, w = l.points[0][:3]
    l.kind, l.points = 'HLD', [(t, cell, w, True), (l.last if end is None else e.t(end), cell, w, True)]


def head(m, key, cell, w):
    """Moves the head of a long note (only the head; its path goes on as it was)."""
    l = e.long(m, key); l.points[0] = (l.points[0][0], cell, w, *l.points[0][3:])


# 4-7: four holds in a stair, a key apart. At most two of them in either half at once: a hand
# spreads over its half and holds two, as PJSK has it. Nothing goes.
# 15.5: a critical slide that shakes a third of a key every 1/32: an effect. One HOLD, its flick up stays.
hold(e.long(15.5, 9))
# 15: a flick up beside the end of a hold; rounding made them share a key: it moves one left.
e.place(15, 7, 6, 3)
# 19.5: the two heads of a pair share a key after rounding (they touch in PJSK): the wide one gives it up.
head(19.5, 12, 10, 3)
# 30.25, 30.5, 30.75: slides that grow for one tick and snap back on the beat: a flash. Straight.
for m, key in ((30.25, 9), (30.5, 5), (30.75, 9)):
    l = next(l for l in e.c.longs if l.tick < e.t(m) < l.last and l.at(e.t(m))[0] <= key < sum(l.at(e.t(m))))
    l.points = [p for p in l.points if not e.t(m) < p[0] <= e.t(m) + 4]
hold(e.long(30, 9))
# 62-64: two slides from the edges grow over the whole field and the middle keys land on both.
# Each hand stays on its own edge and strikes its half of the middle (one hand over half the
# field); at 63.75 the two halves are those two strikes. Nothing goes.
# 64, 76-79, 171-179: every ribbon draft.py drew is a guide that only trails a note: the flash after
# the two slides end at 64, the way the hand goes at 76-79 (an AIR line below), and the stubs that
# carry the holds of 171-179 on to the next bar. Lines behind notes: none.
e.c.crushes = []
# 68.5-71, 76.5-79: one hand holds the slide that sways in the middle; the other flicks off one
# side and a guide takes it over that slide to the other side, 0.6 s, six times. draft.py
# leaves them since the guides end a tick before the notes. A hand at a time in the air: AIR lines.
for m, key, key2 in ((68.5, 1, 12), (69.5, 12, 1), (70.5, 1, 12), (76.5, 13, 3), (77.5, 3, 10), (78.5, 8, 3)):
    e.line(m, key, m + .5, key2)
# 113-115, 198.25: two slides of a pair touch in PJSK; rounded, they share a key: one moves a key
# (198.25: a key goes, the stair just before it is in the way).
head(113, 11, 10, 3); head(114, 3, 3, 3); head(115, 11, 10, 3); head(198.25, 11, 11, 2)
# 119.125: a flick across the field while the right hand holds two holds on the right: it cannot
# lift, so its half is an ExTAP alone; the left hand flicks.
e.air(119.125, 12, '')
# 139: two critical slides that swap places every 1/16: an effect. Two holds side by side for one hand.
for key in (1, 5): hold(e.long(139, key))
# 140.5: the same with two slides in the middle; at 141 critical slides start on them and both
# pairs bend out and back together. A hand each: it holds its slide straight, strikes the
# critical one there at 141 and follows it; the slide under it ends then (the two ran as one).
for key in (6, 8):
    l = e.long(140.5, key); straight(l, 140.5, 141); hold(l, 141); l.air = ''
# 142.75, 144.75, 148.375: a key beside a long end shares a key with it after rounding.
e.place(142.75, 11, 10, 3); e.place(144.75, 3, 3, 3); e.place(148.375, 0, 0, 2)
# 169-170.5: the left slide shakes from edge to edge every 1/32 with two critical ones on it and a
# headless twin, while the right hand runs 1/16. The left hand: the slide straight to 169, there it
# strikes the two critical ones and holds them straight; the twin goes.
l = e.long(166.75, 1); l.kind, l.points = 'HLD', [l.points[0], (e.t(169) - 6, 0, 4, True)]
for l in [l for l in e.c.longs if e.t(169) <= l.tick <= e.t(169) + 2 and l.points[0][1] < 8]:
    if l.tick != e.t(169): e.c.longs.remove(l)
    else: cell = l.points[0][1]; l.kind, l.ex, l.points = 'HLD', True, [l.points[0][:3] + (True,), (l.last, cell, 4, True)]
# 172.5, 174.75, 176.5, 178.5: the slides that sweep in shake for a quarter: straight. 178.5: the
# one beside it shakes the same way: a HOLD with its flick up.
for m, key, a, b in ((172, 8, 172.5, 172.75), (174, 4, 174.75, 175), (176, 9, 176.5, 176.75), (178, 4, 178.5, 178.75)): straight(e.long(m, key), a, b)
hold(e.long(178.5, 9))
# 224-225: holds stacked on the left slide (0-4, 0-8, 0-12) and traces flicking right over them.
# Left hand: the slide and 0-8; the right one strikes the free part of 0-12 with 12-16 and holds
# it (a hand over its half). 224.5: the flick over the whole field comes while both hands hold:
# out. 224.75, 225: the flicks on the ends of 0-12 and 0-8 come with a flick up beside them: that is the motion.
e.cut(224.5, 8); e.cut(224.75, 4); e.cut(225, 4)
save(e, 388, 36)
