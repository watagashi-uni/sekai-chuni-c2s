"""Henceforth MASTER"""
from song import *
from draft import path, trail
e = start()
e.c.lines.clear()

# 16-23: the two-note sweeps at 95 ms constantly share a
# border with independent taps. Each guide starts on a real
# strike. Move straight to the end, lifting only at 20.
e.clear(16, 24, ('FLK',))
for g in e.source.longs:
    if g.kind != 'GUIDE' or not e.t(16) <= g.tick < e.t(24):
        continue
    start, end = path(g)
    m, x, y = g.tick/384, start[1], end[1]
    e.cut(m, x)
    mid = (x+y)//2
    e.slide((m, x, 4), (m+.125*(mid-x)/(y-x), mid, 4),
            (m+.125, y, 4), air='AUR' if g.last == e.t(20) else '')

# 25, 28, 29 and 41: each unplayed mirror has neither
# a head nor an end. Draw the complete outline once without
# adding another strike to the real arm or centre hold.
for g in e.source.longs:
    if not g.head and not g.end and int(g.tick/384) in (25, 28, 29, 41):
        ghost = next(l for l in e.c.longs if l.tick == g.tick and not l.air)
        e.c.longs.remove(ghost)
        e.c.crushes.extend(trail(g))

# 26-27: the raised hand comes back where the other passes
# through the centre. Put each trace head on its outgoing side.
for m, x in ((26.25, 8), (26.75, 5), (27.25, 8)):
    arm = e.long(m, 5)
    arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True

# 30: the second arm starts on the opposite side.
arm = e.long(30, 5)
arm.points[-1] = (arm.last, 9, 3, True)
# 32 and 64: the gold strike splits into two played arms.
# Give each one half of the original head and its own release.
for m, x, w in ((32, 0, 8), (64, 4, 4)):
    e.cut(m, x)
    for arm in e.c.longs:
        if arm.tick == e.t(m):
            y = x if arm.points[-1][1] < 8 else x+w
            arm.points[:1] = [(arm.tick, y, w, True),
                              (arm.tick+2, *arm.at(arm.tick+2), False)]
            arm.ex = True

# 37: the three much faster outward pairs clear the tap
# hand in one swipe and keep their original flicks.
# 57: the second curve starts on a trace next to the first
# tip. Keep the middle hold down and continue the moving arm.
arm = e.long(57, 11)
tail = e.long(57.25, 8)
arm.points[-1] = (arm.last, 5, 6, True)
arm.points.extend(tail.points[1:])
arm.air = tail.air
e.c.longs.remove(tail)
e.kind(59.1875, 4, 'CHR')

# 72-73: the short tapers move only slightly alongside the
# pickup. Keep them on the floor with straight, even edges.
e.clear(72.6875, 72.88, keys=(6, 16))
e.slide((72.6875, 7, 2), (72.78125, 9, 2), (72.875, 11, 2))
e.cut(73.75, 1)
e.clear(73.75, 73.9, ('FLK',))
e.slide((73.75, 1, 3), (73.8125, 4, 3), (73.875, 7, 3), ex=True)

# 73: keep the narrow pickup clean after a wide centre hit.
e.kind(73.6875, 9, 'CHR')

# 75-80: one final lift lasts through the long decaying guide.
# Keep both quiet ending taps independent. Their tapering
# echoes have no ups and do not call for extra hits.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick >= e.t(75.875):
        if g.tick == e.t(75.875):
            e.note(75.875, 0).air = ''
            e.c.lines.append(Line('CHR', [(t, 0, round(w, 3), 5., t == g.last)
                                          for t, _, w, _ in path(g)]))
        else:
            e.c.crushes.extend(trail(g))

# 5 and 6: alternate the flicks over the rests, starting on the right.
for m, x, y in ((5.5, 11, 8), (6.25, 3, 5)):
    e.line(m, x, m+0.25, y)
# 27: hold both slide releases up to the next chord.
e.line(27.5, 0, 27.75, 0)
e.line(27.5, 11, 27.75, 11)
# 32, 60 and 64: carry the left-hand flicks to the next hits while the
# right hand takes the offbeats.
for m in (32.75, 60.5, 64.75):
    e.line(m, 0, m+0.25, 0)
# 34: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(34.875, 12, 35.125, 11)
# 71: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(71.25, 0, 71.5, 0)
# 72: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(72.75, 1, 73, 4)
save(e, 484, 29)
