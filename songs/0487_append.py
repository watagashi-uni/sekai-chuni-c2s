"""ダイジョブですか？ APPEND"""
import sys
from song import *
from draft import drawing
e = start()

# 13: a wide flick up on either side of the hold that began at 12.5 in the middle. The hand on the
# hold strikes its side with an outer finger and cannot lift: an ExTAP, no AIR. The other side flicks.
e.air(13, 12, ''); e.kind(13, 12, 'CHR')
# 29: the outer holds end in a flick up while the inner ones go on to 29.25 in the same hands (and the
# broad slides under them to 32): the hands lift once, at 29.25, where the inner ones end.
e.long(29, 1, end=True).air = ''; e.long(29, 14, end=True).air = ''
# 29.25-30: the two broad slides grow over the whole field and glitch, a new width every 4 ticks: an
# effect, kept as PJSK draws it.
# 43.375: all four holds have real attacks. The last one
# starts on the old strip's unjudged four-key tip. Leave
# a clear frame to restrike it and keep the four releases together.
e.restrike(43.375, 0, hold=True)
# 50-52.75: the four lanes glitch around GAME OVER. Join matching lanes
# across the lettering to keep both bursts without adding heads at 51.
# Only the unjudged letters become black ribbons.
a, b = e.t(50.75), e.t(51)
e.c.longs = [l for l in e.c.longs if not a < l.tick < b]
for key in (1, 5, 9, 13):
    before, after = e.long(50, key), e.long(51, key)
    assert before.last == a and before.points[-1][1:3] == after.points[0][1:3]
    before.points[-1] = (a, *before.points[-1][1:3], False)
    before.points.extend([(b, *after.points[0][1:3], False), *after.points[1:]])
    before.air = after.air
    e.c.longs.remove(after)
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
# 96-97: the slide under the run glitches narrower twice: an effect, kept.
# 104.5, 112.25-113.4: a hand's flicks up 0.12-0.24 s apart; only the last is kept (the draft's rule, which
# missed these where two AIRs of a hand come at once).
e.air(104.5, 8, '')
for m in (112.25, 112.375, 112.625, 112.875, 113.125, 113.25, 113.375): e.air(m, 1, '')
# 121.75-122: critical traces sweep right while the other hand holds the
# left edge. The draft slide includes both narrow steps, with no extra flicks.
# 125: a flick up on a hold over the whole field, and up again every 1/8 on it: one hand holds, the other
# flicks. A hold on the left half that lifts at its end; on the right an AIR line from 125 with a plate for
# each flick, its end the last one (125.375); no plate 0.25 s before the keys at 125.625.
e.drop(125, 0); e.cut(125, 0); e.clear(125.1, 125.4, ('FLK',))
e.hold(125, 125.5, 0, 8, air='AIR')
e.add('CHR', 125, 8, 8); e.line(125, 12, 125.375)
e.plates((125.125, 8, 8, 5.0), (125.25, 8, 8, 5.0))

# 80.5: the left-going traces cross two genuine rightward slides.
# Rub across each, keeping the next slide head clear of an invented tail.
for m in (80.53125, 80.78125): e.swipe(m, 10, 'L')
e.long(80.75, 2).ex = True

# 60, 78 and 79: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x in ((60, 8), (78, 11), (78.5, 0), (79, 8), (79.5, 0)):
    e.line(m, x, m+0.25, x)
# 60: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(60.25, 4, 60.5, 4)
# 73: carry the paired slide releases over the gap to the two new
# heads.
e.line(73.75, 0, 74, 0)
e.line(73.75, 13, 74, 12)

# 105.4375: lift once as the pulse narrows, with the other hand taking
# the centre hit. At 122 lift the last right trace with the left
# release.
e.air(105.4375, 0)
e.air(122, 13, 'AUR')

# 17.25: the lone up trace falls in the middle of a broad
# strip. Hold its side, lift from the centre pair with the
# other hand, then lift off the taper at 17.6875.
e.kind(17.25, 7, 'CHR')
e.air(17.25, 7)
save(e, 487, 37)
