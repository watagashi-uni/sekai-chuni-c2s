"""snooze APPEND"""
from song import *
e = start()
pjsk = load_pjsk(sys.argv[1])
# 0, 2: the first gold tap starts two branches. The left strip runs
# on at 2. Put the second downbeat on the free right half, then open
# both paths to their original width without stacking their heads.
for m in (0, 2):
    e.cut(m, 8)
    for l in e.c.longs:
        if l.tick == e.t(m): l.ex = True
for l in e.c.longs:
    if l.tick == e.t(2):
        x = 0 if l.last == e.t(3) else 8
        l.points[:1] = [(l.tick, x, 8, True), (l.tick + 2, 0, 16, False)]

# 17.625, 23: check.py's 3 hands are two. 17.625: a slide narrowed to the middle with keys at both edges
# (one hand holds it and strikes its own edge, as hands.py finds). 23: a slide head 8 keys wide between
# two side keys: each hand takes a side and half of the head.
# 30.75: critical taps each with a critical trace on them 1/64 later, stepping left: short HOLDs (draft).
# 35-36.5: four widening traces leave each gold tap in 100 ms.
# Swipe them in one motion while the opposite hand lifts.
for m in (35, 35.6875, 36.5):
    e.swipe(m, 1, 'R', head='CHR')
for m in (35.5, 35.875):
    e.swipe(m, 14, 'L', head='CHR')

# 39.5: six narrow traces travel steadily left at 100 ms each.
# One continuous swipe carries the hand into the full-width lift.
for i, key in enumerate((11, 9, 8, 7, 5, 4)):
    n = e.note(39.5 + i/16, key, ('TAP', 'CHR'))
    n.kind, n.flick = 'FLK', 'L'
# 40.5-41.2: full-width keys over the slides: PJSK's own (check.py's notes on long notes).
# 41.875: both hands sweep in and back out with one shared centre
# trace. The last two flicks lead straight into the side holds 25 ms
# later. Protect their heads without requiring another slide release.
e.swipe(41.875, 1, 'RRRRLLL', head='CHR')
e.swipe(41.875, 14, 'LLLRRR', head='TAP')
# A symmetric six-key flick sees a stationary centre if both hands
# touch the same row. Let the left hand take it one key off symmetry.
e.place(41.9375, 7, 5, 5)
for key in (1, 14): e.long(42, key).ex = True

# 66.875-67.75: the centre tap leads into a fork. The trace at 67
# is held through the split, not another press. Keep both lifts.
e.cut(66.875, 7)
left = e.long(66.875, 7)
right = e.long(67, 7)
right.points.insert(0, left.points[0])
right.points[1] = (*right.points[1][:3], False)
# 68-75.5: a guide stays at one edge for a bar or two while that hand flicks up on it again and again,
# 1/32 to 1/8 apart, and the other hand plays the tune; then the sides swap. The draft lifts that hand
# into an AIR line along the guide, but under two of them (68-70, 72-74) it still has the flicks as FLKs
# on the floor, which the lifted hand cannot strike. One AIR line each, and a plate on it where each flick
# is (the 0120 way, 幾望の月 11.5 every 1/32): the hand stays up and beats in the air. Where the line comes
# down on the guide's last flick (a critical tap at 70, 71, 72, 74, 75), that is the landing, not a plate.
# 75-75.5: the guide stays over 11-16 to its last flick; the draft's line slants down onto the tune's
# critical tap at 5-11, which is the other hand's: the line ends in the air there.
e.line(75, 11, 75.5)
e.kind(75.5, 6, 'CHR')
for l in [l for l in e.c.lines if e.t(68) <= l.points[0][0] <= e.t(75)]:
    t0, cell, w = l.points[0][:3]; t1 = l.points[-1][0]; h = l.points[0][3]
    lands = any(n.tick == t1 and n.cell < cell + w and cell < n.cell + n.width for n in e.c.notes)
    flicks = sorted({n.tick for n in pjsk.notes if n.trace and n.flick == 'U' and t0 < n.tick <= t1 - lands and abs(n.cell + n.width / 2 - cell - w / 2) <= 1.5})
    assert len(flicks) >= 7, (t0, flicks)
    e.clear((t0 + 1) / 384, (t1 + 1) / 384, ('FLK',), keys=(cell, cell + w))
    for t in flicks: e.c.crushes.append(Crush(t, cell, w, h, 1, cell, w, h, 38400, 'NON'))

# 29 and 30: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((29.75, 8, 11), (30.25, 5, 0)):
    e.line(m, x, m+0.1875, y)
save(e, 554, 33)
