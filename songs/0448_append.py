"""Sage APPEND"""
from song import *
e = start(1)
# intro: the side beats give way where the middle has a note (three places at once)
for i in range(16):
    m = 2+i/4
    if any(n.tick == e.t(m) and 3<n.cell<12 for n in e.c.notes): e.cut(m, 0); e.cut(m, 15)
# 9.75, 67.875, 80.75: the releases and later gold pairs already
# lift outwards. Leave them visible without the stacks of plates.
# 43.875-47.75 (PJSK 42.875-46.75): the right slide narrows to the
# edge. Keep it on the floor so the thumb can take the last keys of
# the 69 ms stairs while the outer fingers stay on the slide.
# 48: alternate the fast trill across the field. Keep its original
# three keys on the right so it clears the last step of the stairs.
for i, n in enumerate(sorted((n for n in e.c.notes if e.t(47.87)<=n.tick<=e.t(49.42) and n.cell == 13), key=lambda n:n.tick)):
    if i % 2: n.cell = 5
    if i % 6 == 0: n.kind = 'CHR'
# 51 55 59 63: two narrow holds with a melody between. One hand covers half the field: its outer
# fingers hold the two, the middle one plays the key that lies across the gap (the game's 1100
# MASTER, 2-4; there the two are broad and touch). Nothing goes. The other hand plays the beats.
for m, key in ((51, 2), (55, 10), (59, 6), (63, 6)):
    held = sorted((l for l in e.c.longs if e.t(m-.9)<=l.tick<=e.t(m-.74) and l.last-l.tick>384), key=lambda l: l.at(e.t(m))[0])
    assert len(held) == 2, (m, len(held))
    beat = next(l for l in e.c.longs if e.t(m+.43)<=l.tick<=e.t(m+.45))
    # up together: the flicks that sweep over the field at the end, 0.02 s apart, are in that
    for l in held:
        l.points = [q for q in l.points if q[0]<e.t(m+.5)]
        l.points.append((e.t(m+.5), *l.points[-1][1:3], True))
        if len({q[1:3] for q in l.points}) == 1: l.kind, l.points = 'HLD', [l.points[0], l.points[-1]]
    e.c.notes = [n for n in e.c.notes if not (n.kind == 'FLK' and e.t(m+.49)<=n.tick<=e.t(m+.56))]
    for l in (*held, beat): l.air = 'AUL' if l.at(e.t(m+.5))[0]<8 else 'AUR'
    for q in (-.375, -.125, .125, .25, .375): n = e.note(m+q, key+2, ('TAP',)); n.cell, n.width = key, 4
    if key == 6:
        # These two lie in the middle with beats on either side (PJSK's IMAWANOKIWA APPEND, 34): a
        # hand has one each, the beats are for its outer finger. It cannot lift, so no AIR there;
        # a beat around a held key shows two keys free beside it.
        for q in (-.3125, -.0625): next(n for n in e.c.notes if n.tick == e.t(m+q) and n.air).air = ''
        for q in (.1875, .3125): n = next(n for n in e.c.notes if n.tick == e.t(m+q)); n.cell, n.width = 2 if n.cell<8 else 8, 6
        beat.points = [(t, 12 if a>8 else 0, 4, *shown) for t, a, w, *shown in beat.points]
for m in (67.875, 80.75):
    for k, a in ((2, 'AUL'), (12, 'AUR')): e.kind(m, k, 'CHR'); e.air(m, k, a)
# 86.75-89 (PJSK 85.75-88): the left hand travels through
# the final trace into a trace-headed slide 52 ms later. Keep
# the two hands side by side until both reach the left edge.
# Let finish() fit the rising staircase before joining the turn.
# 22 and 26 (PJSK 21 and 25): tap once, then sweep out and back.
# The return starts on a trace beside the other hand's flick. Keep
# the free-hand crossing at 64 and the one-way stairs at 77 and 83.
e.swipe(22.5625, 14, 'L', head='TAP')
e.swipe(22.8125, 1, 'R')
e.swipe(26.5625, 1, 'R', head='TAP')
e.swipe(26.8125, 14, 'L')
e.swipe(64.125, 1, 'R', head='TAP')
e.swipe(77.75, 13, 'L', head='TAP')
e.swipe(83.0625, 1, 'R')

# 56: both hands rise on the chord. Land the left on the hold and let
# the right finish in the air.
e.line(56.25, 0, 56.4375, 0)
e.line(56.25, 8, 56.4375)

# 78: finish the descending stair with the left hand and flick the
# middle key to the right. Reverse hands for the next double.
e.air(78, 4, 'AUR')

# 34.5: four left brushes, each from a fresh right tap. At 44.25 and
# 44.75 sweep right from the edge while the other hand holds the wide
# strip.
for i in range(4):
    e.flicks(34.5 + i/8 + 1/32, 1/32, 'LLL')
for m in (44.25, 44.75):
    e.flicks(m + 1/24, 1/24, 'RRR')
save(e, 448, 36)
