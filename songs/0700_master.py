"""魔法少女とチョコレゐト MASTER"""
from song import *
e = start()
# 1: only the small centre tap is struck; the flashing sheet has no
# head of its own. Start it from the tap, inside the scroll jump.
e.cut(1, 7)
arm = e.long(1, 7)
arm.points[:1] = [(e.t(1), 7, 2, True), (e.t(1)+2, 0, 16, False)]

# 5, 35 and 63: a mirrored R is drawn on the gold hold. Nothing of
# it is played, so it is black lines on the hold and not two more
# slides. The side flick at the end is the hand leaving the hold.
R = [[(6, 0), (6, 1)], [(4.6, .02), (7.4, .02)], [(4.6, .98), (7.4, .98)],
     arc(6, .75, 5.2, .25, .5, 1.5, 8), [(3.4, .5), (1.4, 0)]]
for m, x, way in ((5.75, 8, 'AUR'), (35.75, 0, 'AUL'), (63.75, 8, 'AUR')):
    e.c.longs = [l for l in e.c.longs if l.kind == 'HLD' or not e.t(m) <= l.tick < e.t(m+.25)]
    e.cut(m, x)
    e.cut(m+.25, x)
    hold = e.long(m, x)
    hold.ex, hold.air = True, way
    write(e, m, .25, R, x)

# 8, 32-33 and 60-61: the side flicks a quarter apart belong to the
# two hands in turn. The other hand takes the wide up in between.
for m, x in ((8.75, 12), (32.125, 13), (33.125, 13), (60.625, 13), (61.625, 14)):
    e.air(m, x, 'AUR')
e.long(19.25, 8, end=True).air = 'AIR'

# 13: both hands spread out of the middle in 23 ms. Brush only the
# keys beyond the tap and the tail.
for m, k, x, way in ((13.765625, 1, 0, 'L'), (13.765625, 13, 13, 'R')):
    n = e.note(m, k)
    n.kind, n.cell, n.width, n.flick = 'FLK', x, 3, way

# 17: the tap runs over the held middle into a trace head at the
# edge: one slide. The middle only flashes as it passes and stays
# down in one piece to the lift.
arm, rest = e.long(16.875, 6), e.long(17.140625, 6)
e.c.longs.remove(rest)
arm.points += [(*p[:3], i > 0 and p[3]) for i, p in enumerate(rest.points)]
arm.air = rest.air
e.cut(17.125, 0)
e.cut(17.1484, 9)
e.drop(17.15625, 13)
e.slide((17.125, 0, 5), (17.15625, 11, 5), (17.375, 11, 5), ex=True, air='AIR')

# 20, 45 and 47: a slide ends at the edge under the striped sheet's
# full-width gold head. The free hand strikes the rest of that head.
for m, x, w in ((20.75, 5, 11), (45.25, 7, 9), (47.25, 0, 9)):
    sheet = e.long(m, 8)
    sheet.points[:1] = [(sheet.tick, x, w, True), (sheet.tick+2, 0, 16, False)]
    sheet.ex = True

# 23 and 39: two arms open from one head, half of it for each hand.
for m, x, y in ((23.5, 8, 12), (39.375, 4, 8)):
    arms = sorted((l for l in e.c.longs if l.tick == e.t(m)), key=lambda l: l.at(l.tick+24)[0])
    for arm, c in zip(arms, (x, y)):
        arm.points[:1] = [(arm.tick, c, 4, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 47-49: every gold tap has a thin stem to hold until the next one.
# The draft lost the four shortest.
for m, x in ((47.75, 13), (47.8125, 4), (47.9375, 1), (49.625, 10)):
    e.hold(m, m+1/16, x, 2)
for hold in e.c.longs:
    if e.t(47.75) <= hold.tick < e.t(49.875): hold.ex = True

# 67: both pillars start on gold taps.
for x in (0, 13): e.long(67.375, x).ex = True

# 71: the arms meet and part again along the two guides, a panel
# each sixteenth, and leave the floor on the last side flicks.
e.c.crushes = [p for p in e.c.crushes if p.tick < e.t(71)]
e.clear(71.6, 71.8)
for m, x, xs, way in ((71, 0, (3, 0), 'AUL'), (71.375, 13, (8, 11), 'AUR')):
    arm = e.long(m, x)
    arm.points += [(e.t(71.6875), xs[0], 5, True), (e.t(71.75), xs[1], 5, True)]
    arm.air = way

# 1-4: one hand holds the edge. The other one stays up from each
# flick to the next. 50-51: both hands wait in the air for the pairs.
e.line(1.75, 7, 2, 6)
for m, x, y in ((2.25, 5, 4), (2.75, 4, 1), (3.25, 1, 4), (4.25, 6, 9)):
    e.line(m, x, m+.5, y)
e.line(3.75, 4, 4, 6)
for m, x, y, u, v in ((50.625, 1, 14, 1, 14), (51.5, 1, 14, 4, 11)):
    e.line(m, x, m+.25, u)
    e.line(m, y, m+.25, v)

# 16: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(16.875, 0, 17.125, 0)
# 18 and 19: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((18.4375, 8, 9), (19.4375, 0, 1)):
    e.line(m, x, m+0.3125, y)
# 22: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(22, 0, 22.1875, 3)
# 26: carry the left flick inwards to the next tap.
e.line(26.375, 5, 26.75, 8)
# 26: keep the right hand up from the flick to the next tap while the
# left plays the run.
e.line(26.875, 8, 27.375, 8)
# 39: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(39, 0, 39.25, 3)
save(e, 700, 29)
