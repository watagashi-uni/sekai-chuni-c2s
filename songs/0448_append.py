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
# 50 54 58 62: two holds under a melody in three places -> left and right take turns
for m in (50, 54, 58, 62):
    held = [l for l in e.c.longs if e.t(m+.1)<=l.tick<=e.t(m+.26) and l.last-l.tick>384]
    assert len(held) == 2, (m, len(held))
    for l in held:
        e.c.longs.remove(l); e.c.notes.append(Note('TAP', l.tick, *l.points[0][1:3]))
    e.c.notes = [n for n in e.c.notes if not (n.kind == 'FLK' and e.t(m+1.49)<=n.tick<=e.t(m+1.56))]
    h = [l for l in e.c.longs if e.t(m+1.43)<=l.tick<=e.t(m+1.45)][0]
    if h.points[0][1]>8: h.air = 'AUR'; e.add('CHR', m+1.5, 0, 8, 'AUL')
    else: h.air = 'AUL'; e.add('CHR', m+1.5, 8, 8, 'AUR')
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
