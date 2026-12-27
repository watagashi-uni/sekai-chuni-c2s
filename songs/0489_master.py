"""熱風 MASTER"""
from song import *
from draft import trail
e = start()
e.c.lines.clear()
# 22, 39 and 55: the raised hand comes back on the single
# tap as the other hand finishes its arc.
e.line(22.25, 0, 22.75, 4)
for m, x, y in ((39.375, 0, 0), (39.875, 7, 12),
                (55.375, 9, 11), (55.875, 4, 0)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.375, y)
# The moving tips at 28, 30, 50 and 77 brush the new strikes.
for m, x in ((28.0625, 8), (30.0625, 4), (50.5625, 4), (77.5625, 0)):
    e.kind(m, x, 'CHR')

# 31-34: the two full hits must register independently of
# the hand staying at centre. Strike their exposed left side.
# Keep the original expansions and the taper inside them.
e.place(32.25, 1, 1, 4)
e.place(33, 3, 3, 3)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(32.25)+1:
        e.c.crushes.extend(trail(g))

# 40 and 56: guard the tap beside the inward tip against
# a three-panel contact on the moving hand.
e.kind(40.625, 5, 'CHR')
e.kind(56.625, 8, 'CHR')

# 42: lift at each outer trace as the long note retracts.
# 43: enter the new branch to the left of the returning arm.
for m, x in ((42, 11), (42.5, 0)):
    e.kind(m, x, 'CHR')
    e.air(m, x)
arm = e.long(43.25, 5)
arm.points[:1] = [(arm.tick, 5, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
arm.ex = True

# 46: ground traces slide left into the up. In the three
# scroll jumps keep the centre down. Both crossing strokes
# already cover their trace tips, leaving only their ups.
e.cut(46.75, 5)
e.cut(47, 0)
e.slide((46.75, 5, 4), (46.85, 3, 4), (47, 0, 4), air='AIR')
for m, x in ((48, 11), (49, 0)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'

# 61-62: the centre hits are the three real heads. The
# opposing wave has no input at either end. Trace its outline
# while the player alternates the three original releases.
mirror = next(l for l in e.c.longs if l.tick == e.t(61.5) and not l.air)
e.c.longs.remove(mirror)
g = next(l for l in e.source.longs if l.tick == mirror.tick and not l.end)
e.c.crushes.extend(trail(g))
for m in (61.5, 62, 62.5):
    e.cut(m, 5)
    e.long(m, 5).ex = True

# 66: take the second head on the right of the full flash.
# 79: the two final outward releases share one central head.
for arm in e.c.longs:
    if arm.tick not in (e.t(66), e.t(79)):
        continue
    if arm.tick == e.t(66):
        x, w = 11, 5
    else:
        x, w = (5 if arm.points[1][1] < 5 else 8), 3
    arm.points[:1] = [(arm.tick, x, w, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True

# 18 and 66: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((18.25, 0, None), (18.25, 9, 8), (66.25, 0, 0), (66.25, 8, None)):
    e.line(m, x, m+0.25, y)
# 21, 25, 45 and 71: alternate the slide releases, starting on the
# right. Leave the long notes to the opposite hand.
for m, x, y in ((21, 12, 12), (25, 0, 0), (45, 12, 12), (71.25, 4, 0)):
    e.line(m, x, m+0.25, y)
# 43-46: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x, y in ((43, 0, 5), (44, 11, 12), (45.5, 0, 0), (46, 0, 0)):
    e.line(m, x, m+0.25, y)
# 43: hold both slide releases up to the next chord.
e.line(43.5, 0, 43.75, 0)
e.line(43.5, 11, 43.75, 11)
# 59 and 63: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((59.75, 0, 3), (63.75, 11, 8)):
    e.line(m, x, m+0.375, y)
# 67-75: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((67, 13, 12), (69, 13, 12), (73, 0, 0), (75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 72: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(72.25, 12, 72.5, 12)
save(e, 489, 29)
