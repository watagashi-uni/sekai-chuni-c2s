"""笑えたらえーやん！ MASTER"""
from song import *
from draft import approach, drawing, stroke
e = start()

# 5: the speed change reveals a set of miniature strokes. Some are
# horizontal and have zero duration, so draw those across the field too.
for g in e.source.longs:
    if g.tick // 384 != 5 or g.head or g.end: continue
    for (t, x, w, _), (u, y, v, _) in zip(g.points, g.points[1:]):
        a, b = x + w/2, y + v/2
        if t == u and x == y: a, b = x + .25, x + w - .25
        e.c.crushes.append(stroke(t, a, u, b, 'YEL' if g.ex else 'GRY'))

# 8, 9 and 15: the small unjudged fragments form a picture on top
# of the existing broad strips. Keep the real side attacks and draw the
# fragments, including the ones that became extra overlapping ribbons.
for l in list(e.c.longs):
    if (l.tick == e.t(8.25) and l.points[0][1] == 13 or
            e.t(15.25) < l.tick < e.t(15.5)): e.c.longs.remove(l)
for m in (8, 9, 15, 47, 55, 85):
    figures = [g for g in e.source.longs if g.tick // 384 == m and not g.head and not g.end]
    # 47, 55: the three short flashes repeat over or beside the hold.
    # 85: each alternating hold carries four lines in its own position.
    e.c.crushes.extend(drawing(figures, 'GRY' if m == 55 else 'BLK'))

# 21: each small diamond opens and closes. Both edges matter because
# the centre stays fixed and the width alone makes the flash.
for g in e.source.longs:
    if g.tick // 384 == 21 and not g.head and not g.end:
        for (t, x, w, _), (u, y, v, _) in zip(g.points, g.points[1:]):
            for side in (0, 1):
                e.c.crushes.append(stroke(t, x + .5 + side*(w-1), u, y + .5 + side*(v-1), 'YEL'))

# 38-41 and 65: keep the separate repeat next to each moving tip.
for m, k in ((38.1875, 12), (39.6875, 4), (40.4375, 4), (41.1875, 4), (65.8125, 7)):
    e.kind(m, k, 'CHR')

# 41.625: the wide release feeds a headless return, not a fresh press.
# Mark the full-width join, turn back in and lift from the actual end.
l = e.long(41.625, 4, end=True)
back = e.long(41.625, 4)
l.points.append((back.tick + 2, 0, 9, False))
l.points.extend(back.points[1:])
e.c.longs.remove(back)

# 43-44: the three centre contacts fit under one stationary hand.
e.clear(43.625, 44.25, ('FLK',))
e.hold(43.625, 44.125, 7, 2, ex=True)

# 46 and 54: carry the up flick over the rest to the opposite crossing.
for m, k in ((46.5, 1), (54.5, 13)):
    e.kind(m, k, 'CHR')
    e.long(m + .375, k).ex = True
    e.line(m, k, m + .375, k)

# 51, 63: each centre attack fans out in both directions. Use both
# halves of the one cap without another tap underneath.
for m in (51.8125, 63.875):
    e.cut(m, 7)
    for l in e.c.longs:
        if l.tick == e.t(m):
            l.points = approach(l.points, 5 if l.points[-1][1] == 0 else 8, 3, e.c.notes)
            l.ex = m == 63.875

# 59.8125: the right trace head matches the middle of the live left
# strip. Share its six keys between the hands just at the split and
# ease the two curves back towards their own original ends.
left = e.long(59.625, 2)
right = e.long(59.8125, 7)
left.points[2:] = approach(left.points[2:], 5, 3, e.c.notes)
right.points = approach(right.points, 8, 3, e.c.notes)
right.ex = True

# 62-64: paired up flicks have time to reach the next attacks. Keep
# their landings separate and leave room for the following trill.
e.long(62.875, 1).ex = True
for k in (1, 13): e.kind(62.5, k, 'CHR')
e.line(62.5, 1, 62.875, 1)
e.line(62.5, 13, 62.8125, 13)
e.line(64.125, 12, 64.5, 9)
e.line(64.125, 2, 64.5625, 5)

# 66 and 84: the real gold attack supplies the missing head. The
# headless return and the illustrated hold each start only once.
for m in (66.125, 84.125):
    e.cut(m, 1)
    e.long(m, 1).ex = True

# 68: the paired holds release into a long rest before the wide attack.
for k in (1, 13): e.line(68.625, k, 69.5, 5)

# 78.875: follow the gold start and all eight sharp turns of the guide,
# including the final return under the trace next to the right attack.
l = e.long(78.875, 7)
l.ex = True
l.points = [(l.tick, 5, 6, True), (l.tick+6, 5, 7, False)] + [
    (l.tick + 12 + j*24, 7 if j % 2 == 0 else 1, 8, True) for j in range(8)
] + [(e.t(79.375), 4, 7, True)]

# 9: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(9.5, 8, 9.75, 8)
# 29 and 37: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((29.875, 8, 11), (37.875, 0, 0)):
    e.line(m, x, m+0.25, y)
# 33 and 55: carry the paired lifts over the gap to the two new heads.
for m, x, y in ((33.625, 0, 0), (33.625, 11, 11), (55.125, 0, 0), (55.125, 11, 8)):
    e.line(m, x, m+0.25, y)
# 36 and 37: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((36.25, 0, 5), (37.25, 0, 4)):
    e.line(m, x, m+0.375, y)
# 36: keep the right hand up from the flick to the next tap while the
# left plays the run.
e.line(36.75, 11, 37.25, 8)
# 70-74: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x, y in ((70.375, 0, 0), (72.375, 11, 12), (72.875, 0, 3), (73.875, 11, 9), (74.875, 11, 8)):
    e.line(m, x, m+0.25, y)
save(e, 637, 30)
