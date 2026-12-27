"""こわれちゃった！！ APPEND"""
from song import *
e = start()
T = e.t


# 1-1.5: a tap in the middle (a hold of 2 ticks) and two full-width slides without heads that glitch
# all over the field every few ticks (an effect, kept), ending under a full-width critical trace: two
# flat hands. The tap is their heads, the trace on their ends is the ends.
e.cut(1, 8); e.cut(1.5, 8)
for l in [l for l in e.c.longs if l.tick == T(1) and l.last > T(1.25)]: l.ex = True

# A critical tap on the head of a slide without a head, on the same keys: one ExTAP head (14.375,
# 36.5, 72). 21-22.5: the same with a tap (a hold of no length) under each swish to the right.
for m, key in ((14.375, 8), (36.5, 5), (72, 8)):
    e.cut(m, key); e.long(m, key).ex = True
for m in (21, 21.5, 22, 22.5): e.cut(m, 6)
# A critical trace that only marks the end of a slide: the hand is there already. A tail, no ExTAP.
for m, key in ((17.75, 14), (18, 14), (48.2083, 8), (48.75, 8), (66.875, 4)): e.cut(m, key)
# 20.5, 24.5: a hold that ends under a trace flick up on the same keys: the hand lifts off the hold.
# An AIR on its end, not a FLK on the tail.
for m, key in ((20.5, 9), (24.5, 6)):
    e.cut(m, key); e.long(m, key, end=True).air = 'AIR'

# 20.75-22.75 (the left hand's slide kicks its edge at each swish and springs back), 27.75, 29-29.875
# (short slides that zigzag a key to and fro, arrowheads): effects, kept as PJSK draws them.

# 38.25-39: the right hand holds the long slide from 35 and strikes the critical tap beside it; the
# critical slide under that tap only runs back into the held one (no head of its own): gone, the
# tap stays. At 38.5 that slide and a new one cross over to the far sides, twitching at the crossing
# (an effect, kept), and both flick up at 39.
e.c.longs.remove(e.long(38.25, 9))
e.long(35, 14).air = 'AIR'; e.long(38.5, 10).air = 'AIR'

# 43: two slides at the edges and a tap between, then taps between the slides: a hand on each slide,
# the middle for the thumbs (docs/charting.md 7). check.py counts 3 hands at 43.0; they are two.
# check.py's notes on long notes (12-17, 21-22, 26, 44-48) are PJSK's: a hand holds a slide that grows
# wide, or a short hold, and plays beside its thumb with the other fingers on its half; the wide taps at
# 44.625, 46.625, 48.625 lie over the other hand's hold and are struck on their free keys.

# 59.5: one critical tap starts two slides inside the two at the edges, which open to the edges and
# close again, all four flicking up at 59.75: a hand a side. The tap is their two heads, a half each.
e.cut(59.5, 8)
for l in [l for l in e.c.longs if l.tick == T(59.5) and l.points[0][1:3] == (6, 5)]:
    l.points[0] = (T(59.5), *((6, 2) if l.points[-1][1] < 8 else (8, 3)), True); l.ex = True

# 71, 85.5: two flicks up 0.24 s before the same hand flicks up again. 71: the right hand is free
# and takes the middle one; 85.5: it is not (it plays at 85.56), so only the last stays.
e.air(71, 1, ''); e.air(71, 5, 'AIR')
e.air(85.5, 1, '')

# 72-73: lines drawn up the steps of the held slide: along the long note, gone.
e.c.crushes = [z for z in e.c.crushes if not T(72) <= z.tick < T(73)]
# 73.5-74: two sweeps over the field, a trace each 0.04 s, the first plain, the second critical, tied
# together by guides in an X. The hands take turns sweeping right
# over six adjacent traces. No lift or new press at either start.
e.c.lines = [l for l in e.c.lines if not T(73.5) <= l.points[0][0] < T(73.6)]
e.c.crushes = [z for z in e.c.crushes if not T(73.5) <= z.tick < T(74)]
for m in (73.5, 73.75): e.swipe(m, 1, 'R')
# 77.5: both rightward answers start from actual gold taps.
for n in e.c.notes:
    if T(77.5) < n.tick < T(77.75) and n.kind == 'FLK': n.flick = 'R'
e.swipe(77.75, 1, 'R', head='CHR')

# 90-91.5: one critical tap starts two slides on the same keys that wobble in a mirror over the whole
# field (an effect, kept), then leap to the right edge (held to 91.25) and the left (to 91.5) under
# critical traces that mark their ends. A half of the tap each as their heads; the traces are their tails.
e.cut(90, 8)
a, b = e.long(91.25, 13, end=True), e.long(91.5, 2, end=True)
a.points[0] = (T(90), 8, 3, True); b.points[0] = (T(90), 5, 3, True)
for l in (a, b): l.ex = True
e.cut(91.25, 13); e.cut(91.5, 2)

# 33.46875: the last tap of the stair has the same one-step
# trace as its neighbours. Hold it for six ticks before the
# wide pickup. The second pass at 73.75 is a new right swipe
# even though a decorative guide comes back from the right.
e.cut(33+30/64, 12)
e.cut(33+31/64, 12)
e.hold(33+30/64, 33+31/64, 12, 4, ex=True)

# 39: hold both slide releases up to the next chord.
e.line(39, 0, 39.25, 4)
e.line(39, 8, 39.25, 8)
# 73: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(73, 11, 73.25, 8)
# 100: sustain the central flick over the rest and land on the tap.
e.line(100, 0, 100.25, 1)

# 39.25-40.75: the singles are all in the opposite hand. The right
# flicks three times on the paired hits. Then the left takes all four,
# 239 ms apart.
for m, x, way in ((39.25, 8, 'AUL'), (39.5, 8, 'AUR'), (40, 0, 'AUL'), (40.25, 0, 'AUR'), (40.5, 0, 'AUL')):
    e.air(m, x, way)
# 74.25 and 78.25: the left holds both sliding fingers. Flick the right
# up and return it to the outside strip as the left pair lifts.
for m in (74.25, 78.25):
    e.air(m, 11)
save(e, 814, 37)
