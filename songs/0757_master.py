"""ひかりのあつめかた MASTER"""
from song import *
from draft import path, trail
e = start()

# 3-8: the first two small guide strokes go right. The slow arc
# between them follows the existing arm and has no new attack.
e.clear(3.9, 4.2, ('FLK',))
e.clear(8, 8.25, ('FLK',))
e.slide((3.984375, 4, 3), (4.09375, 7, 2), ex=True)
e.slide((8.0625, 0, 3), (8.15625, 3, 2), ex=True)
e.cut(6.09375, 10)
e.long(1, 0).points.append((e.t(6.09375), 9, 3, True))
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(3.984375), e.t(6), e.t(8.0625)):
        e.c.crushes.extend(trail(g))

# 13-15: sweep quickly right, then follow the two slower diagonals
# from their traces on the floor. Neither starts with an up.
e.note(13.5, 2).flick = 'R'
e.c.lines.clear()
e.clear(14, 16)
e.slide((14, 13, 3), (14.5, 5, 3), ex=True)
e.slide((15, 0, 3), (15.5, 8, 3), ex=True)

# 35: one small stroke leads into the right hold. The left hold
# crosses to the growing panel while the right releases to its trace.
e.clear(34.95, 35.625)
e.drop(35.03125, 10)
e.slide((34.96875, 7, 2), (35, 8, 3), (35.03125, 9, 3),
        (35.5625, 9, 3), (35.59375, 12, 3), ex=True)
left = e.long(34.5, 2)
panel = e.long(35.53125, 7)
left.kind = 'SLD'
left.points.append((e.t(35.515625), 4, 3, True))
left.points.extend(panel.points)
e.c.longs.remove(panel)

# 39: the two crossing slides reach trace holds only six ticks
# later. Keep both hands on the ground all the way to the pair of ups.
for x, end in ((1, 11), (12, 0)):
    l = e.long(39, x)
    h = e.long(39.25 + 6/384, end)
    l.points.extend(h.points)
    l.air = h.air
    e.c.longs.remove(h)

# 53-56: the two long arms drift apart and close again on the
# guides. Keep the centre pause and eased return. Offset only hidden
# controls on one arm to disambiguate the two coincident stretches.
e.clear(53.875, 56.5)
for g in e.source.longs:
    if g.kind != 'GUIDE' or g.tick != e.t(53.875):
        continue
    right = g.points[2][1] > 8
    l = e.long(52, 12) if right else e.long(51.5, 1)
    if right:
        l.points[-1] = (g.tick, 7.001, 2, False)
    for t, x, w, v in path(g)[1:]:
        if t in (e.t(54.40625), e.t(55.625)) and right:
            l.points.append((t, 7.001, 2, False))
        elif t in (e.t(54.40625), e.t(54+2/3), e.t(55.3125), e.t(55.625), g.last):
            l.points.append((t, round(x), round(w), True))
        else:
            l.points.append((t, x, w, False))
    if not right:
        l.air = 'AIR'

# 56-58: the spaced critical traces have no swipe direction.
for n in e.c.notes:
    if e.t(56.625) <= n.tick <= e.t(58.375) and n.tick % 96 == 48:
        n.kind = 'CHR'

# 58-60: the two taps start short guides to real ups. The other
# three up traces release existing slides, with no extra flick.
for m in (58.5, 59):
    e.cut(m, 10)
    e.cut(m + .25, 13)
    e.slide((m, 8, 4), (m + .25, 9, 7), air='AIR')
for m, key in ((59.25, 3), (59.75, 7), (60.25, 7)):
    e.cut(m, key)
    e.long(m, key, end=True).air = 'AIR'
# 62: the independent wide tap lands beside the continuing centre.
e.place(62, 4, 3, 2)

# 63-65: seven real attacks head alternating inward staircase holds.
# Keep their widening traces as steps, the two moving starts, and
# only the actual outward sweeps on release. The final one lifts.
for i in range(7):
    m = 63.5 + i/4
    a = e.t(m)
    l = next(l for l in e.c.longs if l.tick == a)
    l.kind = 'SLD'
    e.c.longs = [h for h in e.c.longs if not a < h.tick < a+96]
    e.clear(m + .0625, m + .25, ('FLK',))
    # The three silent holds share the same width in PJSK.
    # Fit the inward steps together so rounding never pinches a side.
    x, w = l.points[-1][1:3]
    sign = -1 if i%2 else 1
    e.glide(w, *((m + j/16, x + sign*dx) for j, dx in enumerate((0, 1, 3, 4), 1)))
    motion = e.c.longs.pop()
    l.points.extend(motion.points[1:])
    if i == 6:
        l.air = 'AIR'
e.cut(65.25, 8)

# 70-73: share the two wide gold strikes between the moving curve
# and its outward swipe, then stay on the left hold through its up.
for m, x in ((70.5, 0), (71, 11)):
    e.place(m, x, 5, 6)
    e.long(m, x).ex = True
e.long(72.75, 0).kind = 'SLD'

# 75: three headless releases fan out from the held left half. Let
# the free hand follow the first, then carry its two remaining lifts
# above the original silhouettes, rather than starting four holds.
arms = sorted((l for l in e.c.longs if e.t(75.5) <= l.tick <= e.t(75.5)+1), key=lambda l: l.last)
for l in arms[1:3]:
    e.c.longs.remove(l)
for l, x in ((arms[0], 4), (arms[3], 0)):
    l.points[:1] = [(e.t(75.5), x, 4, True), (e.t(75.5)+2, 0, 8, False)]
for g in e.source.longs:
    if g.tick in (e.t(75.5), e.t(75.5)+1) and g.last in (e.t(76), e.t(76.25)):
        e.c.crushes.extend(trail(g))
e.line(75.75, 9, 76.25, via=[(76, 9, 4, 5, True)])
e.c.lines[-1].points[-1] = (e.t(76.25), 11, 5, 5, True)

# 81-87: a trace still inside each short tail needs no scrub or new
# tap. Finish on the trace itself with the same finger.
for m, x, out in ((81.75, 13, 12), (82.75, 0, 1), (85.75, 5, 4),
                  (87.75, 3, 4), (87.75, 11, 9)):
    e.cut(m + 6/384, out)
    h = e.long(m, x, end=True)
    h.kind = 'SLD'
    h.points.append((e.t(m)+6, out, 3, True))

# 20: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(20.5, 11, 20.875, 12)
# 25 and 29: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((25.375, 0), (29.375, 12)):
    e.line(m, x, m+0.25, x)
# 25 and 29: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((25.625, 12), (29.625, 0)):
    e.line(m, x, m+0.25, x)
# 32: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(32.375, 0, 32.875, 4)
# 40, 41 and 84: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((40, 0, 0), (41, 11, 11), (84.5, 0, 3)):
    e.line(m, x, m+0.25, y)
# 59: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(59.25, 2, 59.4375)
e.line(59.25, 9, 59.4375, 8)
# 60: bring both hands in from the outer lifts to the narrower chord.
e.line(60.5, 0, 60.6875, 4)
e.line(60.5, 12, 60.6875, 9)
# 73: hold both lifts up to the next chord.
e.line(73, 0, 73.25, 0)
e.line(73, 8, 73.25, 11)
save(e, 757, 30)
