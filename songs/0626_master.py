"""フィッシュアンドTips MASTER"""
from song import *
e = start()
e.c.lines.clear()

# 12.75: the narrow critical traces go right along the edge of a wide
# side flick. Take one short stroke without retriggering the last trace.
e.clear(12.75, 12.875, keys=(0, 5))
e.glide(3, (12.75, 0), (12.8125, 3), ex=True)

# 20.75: the starting edge of the shaking slide can catch the hand
# finishing the inward curve. Keep the separate attack with a gold head.
e.long(20.75, 5).ex = True

# 22 and 30: these only travel three keys, opposite a simultaneous
# lift. Follow the short guides without rubbing to trigger the last flick.
for m, x, y in ((22.75, 4, 1), (30.75, 9, 12)):
    e.clear(m, m + .1)
    e.glide(3, (m, x), (m + .0625, y))

# 25, 33 and 59: four traces in 70 ms with no held starting tap.
# Swipe straight across. Point the later pair away from the shaking tip.
for m, d in ((25, 'L'), (33, 'R'), (59, 'L')):
    e.swipe(m, 9 if m == 33 else 5, d)
    for n in e.c.notes:
        if e.t(m + .625) < n.tick <= e.t(m + .75) and n.kind == 'FLK':
            n.flick = 'L' if m == 33 else 'R'

# 33.6875: align the middle of the swipe halfway from 14 to 9 so
# fingers reach the second flick while still moving left at speed.
e.place(33.6875, 10, 9, 5)

# 26, 34 and 60: a wide contact bridges the shaking tip and a headless
# stop one tick later. Keep the trill, flare over the join, lift at the end.
for m, k, x, w in ((26, 1, 0, 9), (34, 14, 7, 9), (60, 1, 0, 11)):
    l = e.long(m, k)
    h = e.long(m + .125, 8)
    t = h.tick
    l.points[-1] = (t - 2, *l.points[-1][1:3], False)
    l.points.extend([(t, x, w, True), (t + 2, *h.points[0][1:3], False), h.points[-1]])
    l.air = h.air
    e.c.longs.remove(h)

# 28.75: lift left. The right attack is the one that goes in and back
# out through the three gold traces before the right flick.
e.air(28.75, 1, 'AUL')
e.cut(29, 13)
e.glide(5, (28.75, 11), (28.875, 5), (29, 11), ex=True, air='AUR')

# 40.75: keep a straight, gold-headed sweep out of the paired lifts.
e.drop(40.75, 9)
e.glide(3, (40.75, 8), (40.825, 11), (40.875, 13), ex=True)

# 46.75: hold the small left oscillations through the right lift.
# The real attack after the last trace remains at 47 + 1/12.
e.clear(46.75, 47.01, ('FLK',))
e.add('CHR', 46.75, 11, 5, air='AIR')
e.glide(5, *((46.75 + i/24, i % 2) for i in range(7)), ex=True)

# 58.75: the gold steps next to the released curve sweep out to the right.
e.clear(58.75, 59)
e.glide(4, (58.75, 7), (58.875, 12), ex=True)

# 72.5: the right contact shakes while the left hand lifts. Keep the
# next real double after the release, not a series of right attacks.
e.cut(72.5, 13)
e.cut(72.75, 13)
e.glide(3, *((72.5 + i/16, 12 - i % 2) for i in range(5)), ex=True)

# 75, 77: the centre notes fall just 94 ms after the inward strokes.
# Protect them against fingers finishing the slide from either side.
for a in (75, 77):
    for b in (.125, .375, .625): e.kind(a+b, 7, 'CHR')

# 77.875: the left hand lifts while the right follows all the way
# across and back. Keep the three sharp turns and the final half stroke.
e.cut(77.875, 13)
e.cut(78.75, 6)
e.glide(5, (77.875, 11), (78.125, 0), (78.375, 11),
        (78.625, 0), (78.75, 5), ex=True)

# 2, 4, 6, 26 and 34: alternate the flicks, starting on the right.
# Leave the offbeats to the opposite hand.
for m, x, y in ((2.375, 9, 9), (4.375, 4, 4), (6.375, 9, 9), (26.75, 0, 0), (34.75, 8, 11)):
    e.line(m, x, m+0.25, y)
# 13 and 14: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((13, 0), (13.5, 12), (14, 0), (14.5, 12)):
    e.line(m, x, m+0.25, x)
# 46, 50 and 52: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((46.75, 11), (50.75, 0), (52.5, 11)):
    e.line(m, x, m+0.25, x)
# 47 and 49: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((47.25, 11, 8), (47.75, 11, 7), (49.25, 0, 3), (49.75, 0, 4)):
    e.line(m, x, m+1/6, y)
# 48 and 50: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((48.25, 11), (50.25, 0)):
    e.line(m, x, m+0.25, x)
save(e, 626, 30)
