"""ダイジョブですか？ APPEND"""
import sys
from song import *
from draft import drawing
e = start()


def straight(l, m, m2):
    """A long note's glitch between m and m2 (an effect: its width jumps about every few ticks) taken out."""
    a, b = e.t(m), e.t(m2)
    assert any(p[0] == a for p in l.points) and any(p[0] == b for p in l.points), (m, m2)
    l.points = [p for p in l.points if not a < p[0] < b]


# 13: a wide flick up on either side of the hold that began at 12.5 in the middle. The hand on the
# hold strikes its side with an outer finger and cannot lift: an ExTAP, no AIR. The other side flicks.
e.air(13, 12, ''); e.kind(13, 12, 'CHR')
# 29: the outer holds end in a flick up while the inner ones go on to 29.25 in the same hands (and the
# broad slides under them to 32): the hands lift once, at 29.25, where the inner ones end.
e.long(29, 1, end=True).air = ''; e.long(29, 14, end=True).air = ''
# 29.25-30: the two broad slides grow over the whole field and glitch, a new width every 4 ticks: an
# effect. Each hand stays on its half until they part around the run in the middle at 30.
straight(e.long(26, 5), 29.25, 30); straight(e.long(26.5, 9), 29.25, 30)
# 50-52.75: four lanes held by two hands, cut at 50.75 for "GAME OVER" spelt in slides nobody judges,
# all of them glitching. Left as they were, the letters are 13 heads to strike in 0.2 s. The four are
# held through as plain holds and the letters drawn on them in black, like any drawing on a hold.
e.c.longs = [l for l in e.c.longs if not e.t(50) <= l.tick <= e.t(51)]
for cell, m2 in ((0, 52.75), (4, 52), (8, 52), (12, 52.75)): e.hold(50, m2, cell, 4)
a, b = e.t(50.75), e.t(51)
letters = [l for l in load_pjsk(sys.argv[1]).longs if a < l.tick < b and not l.head and not l.end]
e.c.crushes = [z for z in e.c.crushes if not a <= z.tick < b]
e.c.crushes += drawing(letters, seconds=(e.c.seconds(b) - e.c.seconds(a)) / (b - a))
# 56.8-57: short slides from hand to hand, each ending on a critical trace that only marks where it ends:
# PJSK gives it to the finger that is there. A FLK or ExTAP on the end would have to be struck as it lets go.
for m, key in ((56.8125, 12), (56.875, 6), (56.9375, 13), (57, 5)): e.cut(m, key)
# 83.125: nine keys at 0.08 s while both walls are held. check.py counts 3 away from the walls, but they
# go left, right, left: the left wall bulges in as far as the left hand's keys, each hand has one in
# 0.16 s next to the wall it holds (the right one 8-14 from its wall at 13). Kept.
# 85.85: the slide starts where the tap 0.2 s before it was (PJSK lane 4), not on the key of the tap just before.
l = e.long(85.8542, 5); l.points[0] = (l.tick, 3, 2, True)
# 96-97: the slide under the run glitches narrower twice: one hold.
l = e.long(96, 2); l.points = [l.points[0], l.points[-1]]; l.kind = 'HLD'
# 104.5, 112.25-113.4: a hand's flicks up 0.12-0.24 s apart; only the last is kept (the draft's rule, which
# missed these where two AIRs of a hand come at once).
e.air(104.5, 8, '')
for m in (112.25, 112.375, 112.625, 112.875, 113.125, 113.25, 113.375): e.air(m, 1, '')
# 121.75: one sweep of critical traces to the right, 0.03 s apart: all FLK (rounding made two of them 2 keys, TAP).
for m in (121.84375, 121.9375): n = e.note(m, m == 121.9375 and 12 or 8); n.kind, n.flick = 'FLK', 'R'
# 125: a flick up on a hold over the whole field, and up again every 1/8 on it: one hand holds, the other
# flicks. A hold on the left half that lifts at its end; on the right an AIR line from 125 with a plate for
# each flick, its end the last one (125.375); no plate 0.25 s before the keys at 125.625.
e.drop(125, 0); e.cut(125, 0); e.clear(125.1, 125.4, ('FLK',))
e.hold(125, 125.5, 0, 8, air='AIR')
e.add('CHR', 125, 8, 8); e.line(125, 12, 125.375)
e.plates((125.125, 8, 8, 5.0), (125.25, 8, 8, 5.0))
save(e, 487, 37)
