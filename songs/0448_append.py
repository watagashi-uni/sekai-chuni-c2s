"""Sage APPEND"""
from song import *
e = start(1)
# intro: the side beats give way where the middle has a note (three places at once)
for i in range(16):
    m = 2+i/4
    if any(n.tick == e.t(m) and 3<n.cell<12 for n in e.c.notes): e.cut(m, 0); e.cut(m, 15)
e.burst(9.75)
# 44: the held slide is an arm in the air, an ACTION on each stair's first note
e.unhold(43.875, 12, 'CHR')
e.line(43.875, 12, 47.75, via=[(44.25+i/2, 10, 6, 5.0, True) for i in range(7)])
# 48: a trill on one key is two hands in two places
for i, n in enumerate(sorted((n for n in e.c.notes if e.t(47.87)<=n.tick<=e.t(49.42) and n.cell == 13), key=lambda n:n.tick)):
    n.cell, n.width = (12, 4) if i%2 == 0 else (5, 4)
    if i%6 == 0: n.kind = 'CHR'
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
    e.burst(m)
# 80: five stairs of 2-lane keys, 0.05 s a step, each a note longer than the one before:
# 4 keys wide and 2 a step, so that they open evenly from the middle
i = 4
for count in (2, 3, 4, 5, 6):
    at = [80+(i+k)/32 for k in range(count)]; i += count
    e.ramp([(m, next(n for n in e.c.notes if n.tick == e.t(m)).cell) for m in at], 5+count, -2)
# the end: the left hand runs up and stays up over the slide
n = e.note(86.96875, 9); n.kind = 'CHR'; n.flick = ''; n.width = 2
e.line(86.96875, 9, 89, via=[(87.5, 11, 2, 5), (88.2, 13, 3, 6)])
e.c.lines[-1].points[-1] = (e.t(89), 14, 2, 7.0, True)
save(e, 448, 36)
