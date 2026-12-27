"""SToRY MASTER"""
from song import *
from copy import copy
from draft import path, trail
e = start()

# 3-5: a single hand follows the changing width of this
# guide, reversing at each pulse before the actual up.
g = copy(next(l for l in e.source.longs if l.tick == e.t(3.875)))
g.points = [(*q[:3], True) for q in g.points[:4]] + [g.points[-1]]
e.cut(3.875, 0)
e.clear(4, 5.01, ('FLK',))
e.c.longs.append(Long('SLD', path(g), air='AIR'))

# 16 and 19: let each solitary lift last through the rest.
e.kind(16.375, 7, 'CHR')
e.line(16.375, 7, 17.25, 0)
e.kind(19.875, 8, 'CHR')
e.line(19.875, 8, 20.5, 7)

# 28, 53 and 67: split the played centre keys between the
# two arms. Keep the original contours after the attack.
for arm in e.c.longs:
    if arm.tick in (e.t(28), e.t(53.375), e.t(67.25)):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+3, *arm.at(arm.tick+3), False)]
        arm.ex = arm.tick == e.t(53.375)
e.line(28.25, 0, 28.5625, 0)
e.line(28.25, 12, 28.5, 12)

# 38: show the open side of the wide taps. A new press at
# the original centre can be hidden by the held finger.
e.place(38.125, 1, 5, 4)
e.place(38.375, 4, 4, 4)

# 40: one critical attack already starts the headless scoop.
e.cut(40.75, 8)
e.long(40.75, 8).ex = True

# 45: two stationary flashes with no outward travel.
# Mark their landings and draw their brief, unplayed tails.
for x in (0, 13):
    e.kind(45, x, 'CHR')
    e.note(45, x).flick = ''
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(45):
        e.c.crushes.extend(trail(g))

# 51-52: the free hand carries the up until its tapping
# part resumes. The other hand keeps the entire taper.
e.kind(50.875, 0, 'CHR')
e.line(50.875, 0, 51.125, 5)
e.line(51.875, 11, 52.125, 7)
e.line(52.875, 0, 53.125, 5)

# 57: both hands lift in parallel between the last triples.
for m in (57.25, 57.75):
    e.kind(m, 8, 'CHR')
    for x in (0, 8):
        e.line(m, x, m+.25, x)

# 65-66: the last real tap narrows to two traces 20 ms
# apart. Keep one centred press through both flashes.
e.cut(65.875, 5)
e.drop(65.984375, 7)
e.slide((65.875, 5, 6), (65.984375, 7, 2, False), (66, 7, 2))

# 1 and 2: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((1, 0, 4), (1.375, 11, 7), (1.75, 0, 3), (2.125, 9, 7)):
    e.line(m, x, m+0.25, y)
# 2: hold both flicks up to the next chord.
e.line(2.75, 0, 3, 0)
e.line(2.75, 8, 3, 8)
# 59 and 61: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((59.75, 0, 0), (61.75, 9, 11)):
    e.line(m, x, m+0.25, y)
# 60: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(60, 11, 60.25, 11)
# 60: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((60.25, 0, 0), (60.5, 11, 9)):
    e.line(m, x, m+0.25, y)
save(e, 574, 29)
