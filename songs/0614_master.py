"""スターナイトスノウ MASTER"""
from song import *
from draft import stroke
e = start()
e.c.lines.clear()

# 10-11: both guides head left. Continue the incoming arm
# without a fresh hit; the opposite hand starts on its real
# accent. Lift both through the exits, then alternate hands
# through the two short turns.
e.c.crushes = [p for p in e.c.crushes if p.tick != e.t(10+5/6)]
e.clear(10+5/6, 11.01)
arm = e.long(10+2/3, 0)
arm.points.extend([(e.t(10+11/12), 3, 5, True), (e.t(11), 0, 5, True)])
arm.air = 'AUL'
e.slide((10+5/6, 11, 5), (10+11/12, 8, 5), (11, 5, 5), ex=True, air='AUL')
e.cut(11.5, 9)
e.cut(11.75, 3)
e.cut(12, 5)
e.glide(4, (11.5, 9), (11+7/12, 12), (11+2/3, 9), (11.75, 8))
e.glide(4, (11.75, 3), (11+5/6, 0), (11+11/12, 3), (12, 5), air='AIR')

# 16-19 and 37: hold the free hand up over the real gaps
# as its partner follows the long taper.
e.kind(16, 11, 'CHR')
e.line(16, 11, 17.5, 5)
e.line(18, 0, 18.5, 4)
e.line(19, 5, 19.25, 4)
e.line(37.5, 1, 38, 5)

# 44-45, 52 and 63: the fast pairs are individual strokes.
# At 45.25 both travel left. Lift both hands in the pause
# before that chord, then follow the directions of the taps.
for m, x, way in ((45.25, 9, 'L'), (45.75, 3, 'R'), (63.75, 7, 'L')):
    e.note(m+1/64, x).flick = way
for x, y in ((5, 5), (11, 12)):
    e.kind(45, x, 'CHR')
    e.line(45, x, 45.25, y)

# 49: four separate attacks converge on the held middle.
# Leave the body widths alone. Start each new finger only
# in the unoccupied outside panels.
for m, key, x in ((49.25, 9, 11), (49.5, 0, 0), (49.75, 9, 11)):
    arm = e.long(m, key)
    arm.points[:1] = [(arm.tick, x, 5, True), (arm.tick+3, *arm.at(arm.tick+3), False)]
    arm.ex = True

# 55: the six spokes of each of the four snowflakes have
# no attacks. Draw them over the broad hold at their exact
# ticks. Both ends of each spoke are inside the ribbon.
for g in e.source.longs:
    if e.t(55.25) < g.tick < e.t(55.75) and not g.head and not g.end:
        for (t, x, w, _), (u, y, v, _) in zip(g.points, g.points[1:]):
            e.c.crushes.append(stroke(t, x+w/2, u, y+v/2, 'BLK'))

# 56, 58, 64 and 66: the middle accents are genuine new
# presses on the joined return. Give the free finger an
# exposed target behind the moving arm on its way across.
for m, x in ((56, 2), (58, 10), (64, 10), (66, 2)):
    e.place(m+.5, 4, x, 4)

# 74 and 78: the quick lead-ins are part of the following
# trace-headed strip. Follow the moving taps directly into
# the shakes and preserve the original short return at 75.
for m, x, via, y, gap in ((74, 5, 8, 11, 1/64),
                           (78.25, 0, 3, 5, 1/48),
                           (78+11/12, 5, 3, 0, 1/48)):
    n = e.note(m, x)
    e.cut(m, x)
    e.cut(m+gap, via)
    arm = e.long(m+2*gap, y)
    arm.points.insert(0, (n.tick, n.cell, n.width, True))
    arm.ex = True
e.line(76, 0, 76.5, 0)

# 80-87: all the isolated flashes falling past the long
# taper are critical traces. Keep their separate landings.
for m, x in ((83.5, 11), (84, 7), (86.5, 7)):
    e.kind(m, x, 'CHR')

# 41: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(41, 0, 41.25, 0)
# 41: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(41.5, 11, 41.75, 11)
# 49 and 74: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((49, 11, 11), (74, 0, 4)):
    e.line(m, x, m+0.25, y)
# 75: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(75.75, 0, 76, 0)
# 80: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(80, 8, 80.5, 13)
save(e, 614, 29)
