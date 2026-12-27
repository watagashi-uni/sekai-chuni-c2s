"""その音が鳴るなら MASTER"""
from song import *
from draft import path, trail
e = start()
e.c.lines.clear()

# 0-5: stay on the same centre guide through the scroll
# jump. The second expanding frame has only a trace head
# entirely covered by the first ribbon and no separate end.
arm = e.long(0, 7)
tail = e.long(3.0625, 7)
arm.points.extend([tail.points[0], (e.t(3.875), 4, 8, True), tail.points[-1]])
arm.air = tail.air
arm.ex = True
e.c.longs.remove(tail)
e.drop(3.875, 3)
for g in e.source.longs:
    if g.tick == e.t(3.875) and not g.end:
        e.c.crushes.extend(trail(g))

# 14-18 and 30: the main ribbon stays down. Put the gold
# strikes on the side clear of the moving finger. The last
# one at 18 supplies the actual head of the shorter return.
for m, x, w in ((14, 5, 2), (15, 9, 2), (16, 5, 2), (17, 9, 2), (30, 9, 3)):
    e.place(m, 5, x, w)
e.cut(18, 5)
e.long(18, 7).ex = True

# 19-20: one hand slides from the centre to the side and
# stays raised through the repeated ups. The partner keeps
# the original middle taps. Do not obscure them with plates.
for m, side, tip, last in ((19, 1, 0, 19.875), (20, 12, 11, 20.625)):
    e.cut(m, 7)
    e.clear(m, m+1, ('FLK',))
    e.slide((m, 7, 2), (m+.1875, side, 3), (m+.25, tip, 5))
    # The other repeated ups are covered by the raised hand.
    # Leave space between the actions at this tempo.
    e.line(m+.25, tip, last, via=[(19.5, tip, 5, 5, True)] if m == 19 else [])

# 37-40: each narrow trace run shares a stationary area
# with the head. Keep the short movement with one relay.
for i, (x, y) in enumerate(((11, 8), (9, 7), (8, 5), (7, 4),
                            (0, 3), (1, 4), (3, 5), (4, 7))):
    m = 37+i/2
    e.cut(m, x)
    e.clear(m, m+.07, ('FLK',))
    mid = (x+y)//2
    e.slide((m, x, 5), (m+(mid-x)/(y-x)/16, mid, 5), (m+1/16, y, 5))

# 41-43: the hand waits on the edge while the source
# guides vibrate, then returns along the next traced stroke.
# Draw the vibration above the held key. Keep all outside ups.
e.clear(41, 43.01, ('FLK',))
for m, x in ((41, 5), (41.0625, 11), (41.5, 5), (41.5625, 0),
             (42, 0), (42, 7), (42.5, 0), (42.5625, 5), (43, 5)):
    e.cut(m, x)
e.slide((41, 5, 6), (41.0625, 11, 5), (41.5, 11, 5))
e.slide((41.5, 5, 6), (41.5625, 0, 5), (42, 0, 5))
e.slide((42, 7, 4), (42.0625, 12, 4), (42.25, 12, 4),
        (42.3125, 7, 4), (42.5, 7, 4), ex=True)
e.slide((42.5, 0, 4), (42.5625, 5, 4), (43, 5, 4), ex=True, air='AIR')
for g in e.source.longs:
    if g.kind == 'GUIDE' and e.t(41) < g.tick < e.t(43):
        e.c.crushes.extend(trail(g))

# 49: separate two genuine attacks on opposite hands.
arm = e.long(49.25, 7)
arm.points[-1] = (arm.last, 9, 3, True)
e.long(56.5, 8).ex = True
e.line(56, 0, 56.5)
# 58, 64 and 82: follow the original short stroke and
# the expanding or contracting guides up to their lifts.
e.drop(58.375, 4)
e.slide((58.375, 4, 4), (58.4375, 2, 4), (58.5, 0, 4), ex=True, air='AUL')
for m in (64.5, 82.25):
    g = next(g for g in e.source.longs if g.tick == e.t(m) and g.kind == 'GUIDE')
    points = path(g)
    e.cut(m, points[0][1])
    e.cut(g.last/384, points[-1][1])
    if m == 64.5:
        for i, (t, x, w, _) in enumerate(points):
            if t in (e.t(64.625), e.t(64.84375)):
                points[i] = (t, round(x), round(w), True)
    e.c.longs.append(Long('SLD', points, ex=(m == 64.5), air='AIR'))

# 67 and 75: sweep inwards on the far side of every chord.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(67) < n.tick < e.t(77):
        n.flick = 'L' if (n.tick//96)%2 == 0 else 'R'
        if n.tick >= e.t(75):
            n.flick = 'R' if n.flick == 'L' else 'L'

# 83-86: the stepped trace mirrors the wide arm. Preserve
# the original straight edges, every reversal and the sweep
# through the centre. The final small arc starts on a trace.
e.clear(83, 86.5)
tail = e.long(86.5, 7)
e.slide((83, 0, 4), (83.375, 8, 4), (83.75, 0, 4), (84, 5, 4),
        (84.25, 0, 4), (84.5, 5, 4), (84.625, 0, 7), (85, 12, 4),
        (85.375, 4, 4), (85.75, 12, 4), (86, 7, 4), (86.25, 12, 4),
        ex=True, air=tail.air)
e.c.longs[-1].points.extend(tail.points)
e.c.longs.remove(tail)

# 9, 71, 87 and 89: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((9, 0, 3), (71.25, 1, 0), (71.75, 1, 0), (87.75, 0, 1), (89.75, 9, 11)):
    e.line(m, x, m+0.25, y)
# 29: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(29, 0, 29.25, 1)
# 33: bring both hands in from the outer flicks to the narrower chord.
e.line(33, 0, 33.25, 5)
e.line(33, 11, 33.25, 8)
# 37 and 39: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((37.25, 8, 9), (39.25, 0, 1)):
    e.line(m, x, m+0.25, y)
# 47: carry the left flick straight up to the next tap.
e.line(47, 0, 47.25, 0)
# 79: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(79, 0, 79.25, 0)
e.line(79, 9, 79.25)
save(e, 546, 29)
