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
# 15.5, 30.25-30.75, 139, 140.5, 169-170.5, 172-178.5: slides that shake, flash for a tick, swap places or
# shake from edge to edge: effects, kept as PJSK draws them. (Lane edges as keys: no shared keys to mend.)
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
# 119.125: a flick across the field while the right hand holds two holds on the right: it cannot
# lift, so its half is an ExTAP alone; the left hand flicks.
e.air(119.125, 12, '')
# 219.25: both hands are holding. The full-width release runs
# straight into the next curve, so stay down through its step.
e.long(218.75, 1).air = ''
# 224-225: holds stacked on the left slide (0-4, 0-8, 0-12) and traces flicking right over them.
# Left hand: the slide and 0-8; the right one strikes the free part of 0-12 with 12-16 and holds
# it (a hand over its half). 224.5: the flick over the whole field comes while both hands hold:
# out. 224.75, 225: the flicks on the ends of 0-12 and 0-8 come with a flick up beside them: that is the motion.
e.cut(224.5, 8); e.cut(224.75, 4); e.cut(225, 4)

# 157 and 159: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((157.75, 13), (159.25, 0)):
    e.line(m, x, m+0.25, x)

# 119.5: open out from the gold tap to the right edge. The second trace
# there starts the return to the left just before the next hold.
e.flicks(119.5625, 1/16, 'RRRLLLLL')

# 120: the penultimate stroke crosses the new head on its way left.
e.long(120, 5).ex = True
# 169: both silent layers start on the held left strip, one a
# tick later than the other. Group their heads on the step and
# keep the offset oscillations and independent endings intact.
for l in e.c.longs:
    if e.t(169) <= l.tick <= e.t(169)+1 and l.points[0][1:3] == (0, 4):
        l.points[0] = (e.t(169), 0, 4, True)
        l.ex = True
save(e, 388, 36)
