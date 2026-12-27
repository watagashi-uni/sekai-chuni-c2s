"""ダーリン MASTER"""
from song import *
from draft import path
e = start()

# 0-1: the five pickups stay in the same two keys. One stationary
# touch covers all five, with a relay on each interior pulse.
e.clear(0, 2)
e.slide(*[(m, 7, 2) for m in (0, .5, 1, 1.25, 1.5)], ex=True)

# 11 and 55: each of the four short shaking stabs is a real
# attack. Land on its left strip rather than the instantaneous
# full-width flash which touches the last right-hand release.
for m in (11, 55):
    for i in range(4):
        l = e.long(m + i/8, 6)
        l.points[0] = (l.tick, *l.points[1][1:3], True)
        l.ex = True
    # The continuing centre layer has no new head. Mark the pulse
    # at the join and strike the free right part of the gold key.
    e.cut(m + .75, 7)
    e.add('CHR', m + .75, 11, 4)
    a, b = e.long(m + .5, 7), e.long(m + .75, 7)
    a.points[-1] = (b.tick, 5, 6, True)
    a.points.extend(b.points[1:])
    e.c.longs.remove(b)
    a.ex = True

# 13 and 57: each fanned run stays under the hand on its outer
# edge. Mark the widest point, then lift once at the closing tip.
for m in (13, 57):
    for d, x in ((0, 10), (.25, 1)):
        l = e.long(m + d, x)
        l.points = [(t, a, w, v or t == l.tick+48) for t, a, w, v in l.points]
        l.air = 'AIR'
    e.cut(m + .5, 11)
e.add('CHR', 13.5, 9, 7, air='AIR')
e.cut(57.75, 7)
guides = {g.tick: g for g in e.source.longs if g.kind == 'GUIDE'}
e.c.longs.append(Long('SLD', path(guides[e.t(57.5)]), ex=True, air='AIR'))

# 28: the next right tap sits just 86 ms past a moving tip.
e.kind(28.9375, 11, 'CHR')

# 32-33: keep the actual short swipes from the taps, left then right.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(32.875) < n.tick < e.t(33.5):
        n.flick = 'L' if n.tick < e.t(33) else 'R'

# 33: following through each sweep brushes the next upswipe.
for m, x in ((33, 1), (33.375, 12), (33.75, 1), (33.75, 12)):
    e.kind(m, x, 'CHR')

# 53 and 91: the five wide traces make a single quick outward
# sweep. Cross the middle and the far end with the same hand.
for m in (53.75, 91.75):
    e.drop(m, 2)
    e.add('CHR', m, 0, 8)
    for d, x in ((8, 3), (20, 7)):
        e.add('FLK', m+d/384, x, 9, flick='R')

# 58-59: a side tap feeds a two-beat fan. Follow the guide to
# its outward swipe instead of rubbing again at the end.
for m, x, a, air in ((58, 8, 8, 'AUR'), (59, 5, 0, 'AUL')):
    e.cut(m, x)
    e.cut(m + .5, a)
    e.c.longs.append(Long('SLD', path(guides[e.t(m)]), air=air))

# 3 and 61: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((3.75, 1, 0), (61.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 14, 18, 24 and 80: sustain the flicks over the ground notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((14, 0, 0), (18, 12, 12), (24.5, 11, 8), (24.75, 0, 0), (80.5, 8, 8)):
    e.line(m, x, m+0.25, y)
# 38-48: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x, y in ((38.25, 1, 3), (39.25, 9, 9), (42.25, 9, 11), (43.25, 1, 1), (46.25, 9, 12),
                (47.25, 1, 0), (48.5, 11, 11)):
    e.line(m, x, m+0.25, y)
# 62-67: sustain the flicks over the offbeats on the other side. Land
# on the next slide for that hand.
for m, x, y in ((62.25, 1, 3), (63.25, 9, 8), (66.25, 9, 8), (67.25, 1, 3)):
    e.line(m, x, m+0.25, y)
# 89, 90 and 91: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((89.5, 0, 0), (89.5, 8, 11), (90.875, 0, 0), (90.875, 8, 8), (91.25, 0, 0),
                (91.25, 8, 8)):
    e.line(m, x, m+0.25, y)
save(e, 773, 30)
