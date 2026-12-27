"""ジグソーパズル MASTER: drawn all over, mostly with long notes nobody judges.

draft.py does the jigsaw pieces (two SLIDEs that are one hand, with a node at
the tab). The rest is here, the figures 1 2 3 on the held notes too."""
from song import *
e = start()
def drop(m, m2, *cells):
    """Long notes starting in [m, m2], by the cell they start on."""
    gone = [l for l in e.c.longs if e.t(m) <= l.tick <= e.t(m2) and l.points[0][1] in cells]
    assert len(gone) == len(cells), (m, [(l.tick / 384, l.points[0][1:3]) for l in gone])
    e.c.longs = [l for l in e.c.longs if not any(l is g for g in gone)]
# The guides are areas to look at; only the piece in the middle of 20 says something. Its rim, black like the figures.
e.c.crushes = []
for m, figure, x in ((17.75, 1, 12), (18.75, 2, 4), (21.75, 3, 4)): write(e, m + .045, .165, FIGURES[figure], x, 2.2)
for x in (5, 11): e.draw((20.8125, x), (20.96875, x), color='BLK')
for m in (20.8125, 20.96875): e.draw((m, 1), (m, 15), color='BLK')
# 34, 62: a cross. The upright is held by one hand. Its arm is 1/16 across the whole field past that
# hand: one note where it starts and the arm a drawing
for m, a, b in ((34, 0, 12), (62, 12, 0)):
    drop(m, m + .3, *((5, 5, 0) if a == 0 else (5, 9, 12)))
    e.hold(m, m + .5, 5, 6, air='AIR')
    e.clear(m + .27, m + .29)
    e.add('TAP', m + .21875, a, 4)
    e.draw((m + .21875, a + 2), (m + .28125, b + 2), color='BLK')
# 34.75, 62.75: a heart that breaks. A hand a half, whole; the crack is drawn
for m in (34.75, 62.75):
    drop(m, m + .2, 5, 0)
    round_top = [(m + .17 + .08 * f, 3 * f * f, 8 - 2 * f - 3 * f * f, False) for f in (.25, .5, .7, .85)]
    e.slide((m, 5, 3), (m + .14, 0, 8, False), (m + .17, 0, 8, False), *round_top, (m + .25, 3, 3), air='AIR')
    e.draw((m + .135, 1), (m + .155, 7), (m + .14, 9), (m + .16, 15), color='BLK')

# 22: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(22.75, 0, 23, 0)
# 35 and 63: open out from the paired slide releases to the next chord.
for m in (35, 63):
    e.line(m, 3, m+0.25, 0)
    e.line(m, 11, m+0.25, 12)
# 40 and 68: the paired flicks lead to a single wide hit. Keep both
# hands up to that beat.
for m in (40.75, 68.75):
    e.line(m, 0, m+0.25)
    e.line(m, 11, m+0.25, 11)
# 60: open out from the paired slide releases to the next chord.
e.line(60, 3, 60.25, 0)
e.line(60, 8, 60.25, 11)
# 77 and 78: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((77, 0), (78, 11)):
    e.line(m, x, m+0.25, x)

# 69: land both lifts on one gold attack. At 70.75 and 71
# each new full-width wedge has a critical head of its own.
# Pass left, then right beside the two central tips.
e.long(69, 0).ex = True
e.handoff(70.75, 0, 7)
e.handoff(71, 11, 5)

# 15: continue the inner hold out to the left wall and
# back through the five critical traces. Keep all four
# right taps. Lift together at 16.
e.follow(15, 5)
save(e, 796, 29)
