"""ジェットブラック MASTER"""
from song import *
from draft import stroke
e = start()
e.c.lines.clear()

# 14.75: take the up trace off the tip. A new flick on the strip
# would need a second stroke from the hand that is already there.
e.cut(14.75, 13)
e.long(14.75, 13, end=True).air = 'AIR'

# 16-21: the outer curves stop on two more stationary contacts before
# lifting off the keys. Keep the narrow stops and the two little guide
# moves on the ground. 19.75 turns right back, 21.75 goes straight in.
for m, k in ((16.75, 1), (18.75, 14), (20.75, 1)):
    l = e.long(m, k, end=True)
    stop = e.long(m + .0625, k)
    l.points.extend(stop.points)
    e.c.longs.remove(stop)
e.clear(19.625, 19.9)
e.glide(3, (19.625, 8), (19.75, 13), (19.875, 8))
e.clear(21.75, 21.9)
e.glide(3, (21.75, 0), (21.875, 5))

# 16 and 36: a real full strike follows the opposite edge lift. Land
# beside the live tip, opening back to full size two ticks later.
for m, x in ((16, 4), (36, 0)):
    l = e.long(m, 7)
    l.ex = True
    l.points[:1] = [(e.t(m), x, 12, True), (e.t(m)+2, 0, 16, False)]

# 29-30: both hands have time for two outward lifts. The returning
# hand taps on the left and the last tap opens the left branch of the
# widening ribbon. No separate strike under that branch.
e.air(29.75, 1, 'AUL')
e.air(29.75, 12, 'AUR')
e.cut(30.875, 7)
l = e.long(30.875, 1)
l.ex = True
l.points[:1] = [(e.t(30.875), 0, 8, True), (e.t(30.875)+2, 0, 16, False)]

# 38: take the two trace-headed holds straight from the moving attack,
# retaining the taps in between while the opposite side is held.
for m, k in ((38.25, 13), (38.75, 1)):
    n = e.note(m, 7)
    e.cut(m, 7)
    e.clear(m, m + 1/32, ('FLK',))
    l = e.long(m + 1/32, k)
    l.kind = 'SLD'
    l.points.insert(0, (n.tick, n.cell, n.width, True))

# 43: both releases feed a two-flick sweep inwards. Keep the early
# traces even as the other hand starts the outward slide.
for m, x, d in ((43.5, 8, 'L'), (43.75, 3, 'R')):
    e.add('FLK', m + 1/48, x, 5, flick=d)
    e.note(m + 1/24, 7).flick = d

# 46-48: the free hand lifts through the long sweep. The right guide
# moves slowly into the short left hold, on a separate hand.
e.line(46, 7, 47.75, 13)
e.clear(47.75, 48.01, ('FLK',))
e.cut(47.75, 13)
e.glide(3, (47.75, 13), (48, 8), ex=True)

# 60-62: unjudged edge holds are the ends of the preceding curves.
# Retain the movement and lift without asking for a new gold press.
for m, k, y in ((60.5, 9, 13), (61.5, 4, 1)):
    a = e.long(m, k, end=True)
    b = e.long(m + 1/96, y)
    a.points.extend(b.points)
    a.air = b.air
    e.c.longs.remove(b)
e.note(61.75 + 1/96, 9).flick = 'L'
e.line(60, 2, 60.5, 1)
e.long(60.5, 1).ex = True

# 64-67: point each pair inwards off the edge. At 71 the next tap
# follows the last trace by only 88 ms. Take those four strokes as
# short diagonals and protect the three real repeats beside the tips.
for m, d in ((64.375, 'L'), (64.875, 'L'), (66.375, 'R'), (66.875, 'R')):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m + .125) and n.kind == 'FLK': n.flick = d
for m, x, y in ((71.125, 7, 12), (71.375, 5, 0), (71.625, 7, 12), (71.875, 5, 0)):
    e.cut(m, x)
    e.clear(m, m + .15, ('FLK',))
    e.glide(4, (m, x), (m + .125, y))
for m, k in ((71.3125, 10), (71.5625, 3), (71.8125, 9)): e.kind(m, k, 'CHR')

# 74-75: the six arms alternate hands. Each turns on a contact head
# only 59 ms after its real pickup. Preserve the pause and side lift.
for j in range(6):
    t = e.t(74) + 64*j
    key = 3 if j % 2 == 0 else 11
    n = e.note(t/384, key)
    e.cut(t/384, key)
    e.clear((t+1)/384, (t+16)/384)
    l = e.long((t+16)/384, 8)
    l.points.insert(0, (t, n.cell, n.width, True))
    l.ex = True
e.cut(75, 4)
l = e.long(75, 3)
l.ex = True
l.points[:1] = [(e.t(75), 0, 9, True), (e.t(75)+2, 0, 16, False)]

# 77: one hand stays on the middle curve. The other sweeps across
# the wide traces to all three stops, rising only after the last one.
e.cut(77.25, 4)
stops = [e.long(m + 1/48, k) for m, k in ((77.25, 1), (77.5, 13), (77.75, 1))]
for l in stops: e.c.longs.remove(l)
pts = [(e.t(77.25), 0, 9, True)]
for l in stops:
    if len(pts) > 1: pts[-1] = (pts[-1][0], 0, 16, True)
    pts.extend(l.points)
e.c.longs.append(Long('SLD', pts, ex=True, air='AIR'))

# 84.75: sweep left out of the tiny gold attack.
n = e.note(84.75 + 1/96, 1)
n.kind, n.flick = 'FLK', 'L'

# 88-89: one real strike feeds two overlapping, headless curves.
# Follow the outer silhouette on a single held strip. Draw both inner
# edges as unjudged trails and close the figure along the last guide.
e.cut(88, 1)
outer, inner = sorted((l for l in e.c.longs if l.tick == e.t(88)),
                      key=lambda l: l.points[-1][1])
points = []
for t in sorted({p[0] for l in (outer, inner) for p in l.points}):
    x, w = outer.at(t)
    y, v = inner.at(t)
    points.append((t, x, round(y + v - x, 3), t in (outer.tick, outer.last)))
for l, side in ((outer, 1), (inner, 0)):
    for (t, x, w, _), (u, y, v, _) in zip(l.points, l.points[1:]):
        a, b = x + .5 + (w-1)*side, y + .5 + (v-1)*side
        e.c.crushes.append(stroke(t, a, u, b, 'YEL'))
e.c.longs.remove(inner)
e.clear(89.625, 90)
outer.points = points + [(e.t(m), 0, w, True) for m, w in
                         ((89.75, 11), (89.875, 5), (89.9375, 3))]
e.kind(88, 12, 'CHR')
e.line(88, 12, 89.625)

# 14: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(14.75, 12, 15, 12)
# 31: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(31.25, 0, 13, 31.5, 0)
# 42: keep the right hand up from the hold release to the next tap
# while the left takes the intervening tap.
e.line(42, 12, 42.25, 11)
# 66 and 68: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((66, 11), (68, 0)):
    e.line(m, x, m+0.25, x)
# 69 and 83: keep both hands up from the flicks to the next pair of
# hits.
for m, x, y in ((69.75, 0, 0), (69.75, 9, 12), (83.75, 0, 0), (83.75, 11, 12)):
    e.line(m, x, m+0.25, y)

# 40, 42 and 44: while one hand holds the trembling strip the
# other swipes to the wall, then strikes again on that side.
for m, x in ((40.5, 13), (42.5, 0), (44.5, 0)):
    e.add('FLK', m + 1/96, x, 3, flick='R' if x else 'L')

# 18-22: each gold full-width attack jumps to the side the
# previous strip left free. The other hand plays the taps.
for m, x, w in ((18, 0, 9), (20, 9, 7), (22, 0, 4)):
    e.handoff(m, x, w)
# 35.75: begin the returning taper beside the left tip.
# Lift on the right as the left picks up the broad slide at 36.
e.handoff(35.75, 3, 13)
save(e, 687, 30)
