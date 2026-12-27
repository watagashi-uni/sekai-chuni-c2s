"""天才ロック MASTER"""
from song import *
from dataclasses import replace
from draft import approach, path
e = start()

# 2, 6, 52-56, 67 and 79: take the ground route of the original guide.
# Mark its turns without flattening the eased approach to each corner.
def route(m):
    g = next(l for l in e.source.longs if l.kind == 'GUIDE' and l.tick == e.t(m))
    return path(replace(g, points=[(t, x, w, True) for t, x, w, _ in g.points]))

# 2, 6: finish the short holds by moving inwards. Cross the other
# hand's arc on the next tap and only lift from the final trace.
e.c.lines.clear()
for m, a, b in ((2, 1, 12), (6, 12, 1)):
    e.drop(m - .125, 8)
    e.clear(m + .125, m + .3)
    e.slide((m - .125, 7, 2), (m + .125, 7, 2), (m + .25, 4 if m == 2 else 9, 3))
    e.cut(m + .5, a)
    e.cut(m + .875, b)
    e.c.longs.append(Long('SLD', route(m + .5), air='AIR'))
e.c.crushes = [z for z in e.c.crushes if z.tick not in (e.t(2.125), e.t(6.125))]

# 19, 23, 31, 33, 61, 66 and 97: the headless curves already have
# real attacks. Give each attack to its strip, with no second key below.
for m, k in ((19, 7), (23, 7), (31, 7), (33.875, 4), (33.875, 9),
             (61, 8), (66.875, 13), (97.875, 13)):
    e.long(m, k).ex = e.note(m, k).kind == 'CHR'
    e.cut(m, k)

# 26.5: separate the central start of the two arms. The contact traces
# after the outward tips are swept inwards, not struck again.
for l in e.c.longs:
    if l.tick == e.t(26.5):
        l.points = approach(l.points, 5 if l.points[-1][1] == 0 else 8, 3, e.c.notes)
for k, d in ((4, 'R'), (10, 'L')):
    n = e.note(26.75 + 1/48, k)
    n.kind, n.flick = 'FLK', d

# 28.75: follow the gold diagonal to the left. Only the separate
# right-hand attack at 29 has a lift.
e.cut(28.75, 6)
e.cut(29, 1)
e.glide(5, (28.75, 5), (28.875, 3), (29, 0), ex=True)

# 35-46: carry the short up flicks over the rests on their own sides.
for m, k in ((35.25, 13), (36.25, 7), (43.25, 1), (44.25, 7)):
    e.line(m, k, m + .375, k)

# 38, 46, 88: one hand is coming off the long curve. The other starts
# its own branch from the real tap 26 ms before the trace head.
for m, k, x in ((38.75, 2, 4), (46.75, 12, 7), (88.75, 12, 7)):
    n = e.note(m, x)
    l = e.long(m + 1/48, k)
    l.points.insert(0, (e.t(m), n.cell, n.width, True))
    l.ex = n.kind == 'CHR'
    e.cut(m, x)
    if m != 88.75:
        e.line(m - .375, x + 1, m, x + 1)
        l.ex = True

# 50.75: the two sides sweep back to the middle in 51 ms. Follow
# the left tip and the free right hand inwards, with no new strip.
for n in e.c.notes:
    if e.t(50.75) <= n.tick < e.t(51):
        n.flick = 'R' if n.cell < 5 else 'L'

# 52, 54, 56: play the long guides opposite the wide moving ribbon.
# They turn at the edge, then cross. At 55 the left contact becomes the
# next ribbon without needing to press its trace head again.
for m, k, air in ((52, 4, 'AUR'), (54, 10, ''), (56, 10, 'AUL')):
    e.cut(m, k)
    e.clear(m + .5, m + 1.01, ('FLK',))
    points = route(m)
    if m == 54:
        l = e.long(55, 1)
        points.extend(l.points[1:])
        e.c.longs.remove(l)
    e.c.longs.append(Long('SLD', points, air=air))

# 67: long gold traces sweep across the other moving hand three times.
# Keep each eased return and the last stop without a second gold head.
e.clear(67.125, 68)
e.drop(67.875, 13)
# The hands meet again on the shared step at 67.75. The one going
# right takes the last half of the outward sweep.
e.c.longs.append(Long('SLD', route(67.125), ex=True))

# 69-72: follow the slow releases back in, then shake one key at a
# time on alternating hands. Keep the centre taps between the shakes.
for m, k, x in ((69, 13, 8), (70, 2, 5)):
    e.clear(m + .625, m + 1.01, ('FLK',))
    l = e.long(m + .625, k, end=True)
    l.points.append((e.t(m + 1), x, 3, True))
e.c.crushes = [z for z in e.c.crushes if z.tick not in (e.t(69.625), e.t(70.625))]
for m, x, d in ((71, 11, -1), (71.5, 3, 1)):
    e.cut(m, x)
    e.cut(m + .5, x)
    e.glide(2, *((m + j/8, x + (j % 2)*d) for j in range(5)))

# 76.75: the two traces on each side turn just two keys in 77 ms.
# Follow them straight off the closing tips. A wide hand can miss the
# last flick even after sliding past it.
e.clear(76.75, 76.875, ('FLK',))
for k, x in ((6, 3), (9, 11)):
    e.long(76.75, k, end=True).points.append((e.t(76.8125), x, 2, True))
e.c.crushes = [z for z in e.c.crushes if z.tick != e.t(76.75)]

# 77-80: swap the hand parked at the edge. Follow the left curve in
# to meet the right strip and hold the last gold pulses without a gap.
e.cut(77, 13)
e.cut(79, 13)
right = sorted(n.tick for n in e.source.notes if e.t(77) < n.tick < e.t(79) and n.trace)
e.slide((77, 12, 4), *((t/384, 12, 4) for t in right), (79, 12, 4))
e.cut(79, 1)
e.clear(79, 80.5, ('FLK',))
left = route(79)
left = [left[0]] + [(n.tick, 0, 4, True) for n in e.source.notes
                     if e.t(79) < n.tick < e.t(80.375) and n.trace] + left[1:]
e.drop(80.6875, 6)
e.cut(80.875, 7)
left = [p for p in left if p[0] < e.t(80.62)]
left.extend((e.t(m), 5, 6, True) for m in (80.625, 80.6875, 80.75, 80.875))
e.c.longs.append(Long('SLD', left))

# 97: the full-width gold attack carries an up trace and a headless
# ribbon. Hold left under the original taper while the right hand lifts
# and lands on its own gold oscillation. No flick on top of a one-key tap.
e.clear(97, 97.5)
l = e.long(97, 1)
l.ex = True
l.points[0:1] = [(e.t(97), 0, 8, True), (e.t(97) + 2, 0, 16, False)]
e.add('CHR', 97, 8, 8)
e.line(97, 12, 97.875, 13)

# 1 and 5: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((1, 5, 3), (5, 8, 11)):
    e.line(m, x, m+0.25, y)
# 2 and 6: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((2.875, 12), (6.875, 1)):
    e.line(m, x, m+0.25, x)
# 7, 19 and 83: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((7.75, 11, 12), (19.625, 8, 11), (83.75, 1, 0)):
    e.line(m, x, m+0.25, y)
# 10-13 and 82-84: keep both hands up from the lifts to the next pair
# of hits.
for m, x, y in ((10.5, 0, 3), (10.5, 11, 9), (13, 0, 5), (13, 11, 12), (82.75, 1, 0), (82.75, 8, 11),
                (84.75, 4, 0), (84.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 18 and 101: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((18.75, 0, 0), (101.75, 1, 3)):
    e.line(m, x, m+0.25, y)
# 39 and 40: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((39.75, 3), (40.75, 8)):
    e.line(m, x, m+0.25, x)
# 80 and 82: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((80.125, 9, 12), (82, 0, 4)):
    e.line(m, x, m+0.25, y)
save(e, 631, 30)
