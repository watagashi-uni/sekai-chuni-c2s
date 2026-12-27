"""幽光、1/fのゆらめき MASTER"""
from song import *
e = start()
# 2: the slow out-and-back trace belongs to the right hand.
# A single bend keeps it clear of the left taps.
e.cut(2.5, 7)
e.clear(2.5, 2.8, ('FLK',))
e.slide((2.5, 7, 4), (2.625, 11, 4), (2.75, 7, 4))
# 30 and 32: take both fast traces inward as one flick.
for m, x, way in ((30.25, 3, 'R'), (32.25, 8, 'L')):
    e.note(m+1/64, x).flick = way
    e.note(m+1/32, 5).flick = way

# 33 and 44: both sides rise before the next hit. Keep the
# paired release before the second, stronger chord at 44.
for x, y in ((0, 1), (11, 11)):
    e.line(33, x, 33.25, y)
e.long(45, 5).ex = True
for x, a, y in ((1, 0, 0), (9, 11, 5)):
    e.long(44.5, x, end=True).air = 'AIR'
    e.line(44.625, a, 45, y)

# 53-57: the middle chain changes hands four times. The
# outward trace releases the old arm, while the short inward
# slide takes over the next headless section. Keep all four
# original approaches, with a visible step at each handoff.
arm = e.long(53, 0)
for m, x, air in ((53.5, 11, 'AUL'), (54.5, 0, 'AUR'),
                  (55.5, 11, 'AUL'), (56.5, 0, 'AUR')):
    e.cut(m, 0 if x else 9)
    b = e.long(m-.25, x)
    rest = [p for p in arm.points if p[0] > e.t(m)]
    arm.points = [p for p in arm.points if p[0] <= e.t(m)]
    arm.air = air
    b.points.append((e.t(m)+2, 5, 6, False))
    b.points.extend(rest)
    arm = b

# 57: return from the two final arcs into the narrow chord.
e.line(57.5, 0, 57.75, 4)
e.line(57.5, 11, 57.75, 9)

# 5 and 9: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((5, 0, 0), (5.5, 12, 8), (9, 11, 11), (9.5, 0, 4)):
    e.line(m, x, m+0.25, y)
# 29 and 31: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((29.25, 11, 8), (31.25, 0, 4)):
    e.line(m, x, m+0.25, y)
# 35, 36, 45 and 53: alternate the flicks, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((35.25, 12), (35.75, 0), (36.25, 12), (45, 0), (53, 11)):
    e.line(m, x, m+0.25, x)
# 49: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(49, 11, 49.25, 11)
# 59, 61 and 63: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((59, 1, 0), (61.25, 11, 11), (61.5, 0, 4), (63.25, 1, 0), (63.5, 11, 8)):
    e.line(m, x, m+0.25, y)
save(e, 427, 29)
