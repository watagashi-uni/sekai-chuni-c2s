"""LEMON MELON COOKIE MASTER"""
from song import *
e = start()
# 1: the alternating swipes of the opening end on a trace
# flicked up. Lift there and drop on the first beat.
e.line(1.5, 3, 2, 0)

# 8: the wide block at 8.25 is drawn over a hand that is down
# already and has no judgement. It is a bulge of the held
# strip, not a second press. The hand goes up from its end
# while the partner stays on the block to the right.
gap = 2/384
e.drop(8, 3)
e.drop(8.25, 0)
e.slide((8, 3, 2), (8.25, 3, 2, False), (8.25+gap, 0, 8, False), (8.5, 0, 8, False),
        (8.5+gap, 3, 2, False), (8.875, 3, 2), ex=True)
e.line(8.875, 3, 9.5, 3)

# 9-85: a guide of 1/64 or 1/32 to a trace is one flash of the
# hand off the strike, whether the trace is gold or not. A
# second gold head 20 ms later cannot be struck. Swipe the way
# the guide goes. Off a long note only the cells beside its
# tail need the swipe.
for g in e.source.longs:
    if g.kind != 'GUIDE' or g.last-g.tick > 12:
        continue
    way = 'R' if g.points[-1][1] > g.points[0][1] else 'L'
    for n in e.source.notes:
        if not n.trace or not g.tick < n.tick <= g.last:
            continue
        x, w = g.at(n.tick)
        if abs(n.cell-x) > 1:
            continue
        for o in e.c.notes:
            if o.tick != n.tick or abs(o.cell+o.width/2-n.cell-n.width/2) > 1:
                continue
            o.kind, o.flick = 'FLK', way
            for arm in e.c.longs:
                y, v = arm.points[-1][1:3]
                if arm.last != g.tick or min(o.cell+o.width, y+v) <= max(o.cell, y):
                    continue
                if way == 'L':
                    o.width = y-o.cell
                else:
                    o.cell, o.width = y+v, o.cell+o.width-y-v

# 21, 71 and 89: the cookie, a chequered block on one strike
# whose pieces have no judgement. Hold it once, with the lines
# between the pieces drawn on it. Two of them end on a trace
# flicked up.
for m, n, x, w, rows, air in ((21.5, 21.75, 4, 8, (21.5833, 21.625, 21.6667), 'AIR'),
                              (71.25, 71.375, 0, 8, (71.2917, 71.3333), ''),
                              (89.625, 89.75, 0, 16, (89.6667, 89.7083), 'AIR')):
    e.c.longs = [l for l in e.c.longs if not (e.t(m) <= l.tick < e.t(n) and l.kind == 'HLD')]
    e.cut(m, x)
    e.cut(n, x)
    e.hold(m, n, x, w, ex=True, air=air)
    for row in rows:
        e.draw((row, x), (row, x+w), color='BLK')
    for i in (1, 2):
        e.draw((m, x+w*i/3), (n, x+w*i/3), color='BLK')

# 26: both arms close on the trace flicked up. The tips cover
# it, so they carry the lift.
e.cut(26, 5)
for arm in e.c.longs:
    if arm.last == e.t(26):
        arm.air = 'AIR'

# 40, 52: two arms open from one strike. At 40 each takes its
# half. At 52 the ring is too narrow to halve: the strike is
# the pair of heads itself and needs no key of its own.
e.cut(40, 4)
for arm in e.c.longs:
    if arm.tick == e.t(40):
        x = 4 if arm.points[1][1] < 4 else 8
        arm.points[:1] = [(arm.tick, x, 4, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True
for m, x in ((52, 5), (52.5, 8)):
    e.cut(m, x)
    for arm in e.c.longs:
        if arm.tick == e.t(m):
            arm.ex = True

# 43 and 79: both hands go up on the last strike and stay
# there into the empty bar.
for m in (43, 79):
    for x in (1, 9):
        e.line(m, x, m+.5)

# 48-51: only the first strip on the right is struck. All that
# follow begin on traces and end without a judgement, down to
# the sweep at 50. The right hand stays down and the left one
# plays the four short holds.
arm = e.long(48, 12)
for i in range(1, 9):
    part = e.long(48+i/4, 12)
    e.c.longs.remove(part)
    arm.points.extend(part.points[1:])
arm.air = part.air

# 51 and 63: both hands lift off the wide ends together and
# come down together after the rest.
e.line(51.5, 0, 52, 5)
e.line(51.5, 9, 52, 5)
e.line(63.5, 0, 64, 0)
e.line(63.5, 12, 64, 7)

# 69: four short diagonals, one hand after the other. Keep the
# first tip clear of the second strike.
arm = e.long(69.125, 0)
arm.points[-1] = (arm.last, 3, 3, True)

# 71 and 89: the melon hangs on its stalk. The trace is the
# crossbar at the top, right on the end of the strip. Widen
# the tail itself to it.
for m, x, w in ((71.125, 9, 6), (89.5, 4, 8)):
    e.cut(m, x)
    arm = next(l for l in e.c.longs if l.last == e.t(m) and l.tick == e.t(m)-(48 if m < 80 else 96))
    end, y, v, _ = arm.points[-1]
    arm.points[-1:] = [(end-2, *arm.at(end-2), False), (end, x, w, True)]

# 7 and 84: carry the left-hand slide releases to the next hits while
# the right hand takes the ground notes.
for m in (7.25, 84.75):
    e.line(m, 4, m+0.25, 0)
# 7: carry the right slide release outwards to the next hold.
e.line(7.75, 7, 8, 8)
# 8: keep the right hand up from the hold release to the next tap while
# the left follows the long note.
e.line(8.25, 8, 8.5, 8)
# 11, 38 and 39: alternate the flicks, starting on the right. Leave the
# ground notes to the opposite hand.
for m, x, y in ((11.75, 12, 8), (38.75, 0, 0), (39.25, 12, 12)):
    e.line(m, x, m+0.375, y)
# 33: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(33.25, 12, 33.5, 9)
# 33, 39, 53 and 65: keep both hands up from the lifts to the next pair
# of hits.
for m, x, y in ((33.75, 3, 4), (33.75, 8, 12), (39.75, 3, 4), (39.75, 9, 8), (53.75, 3, 0),
                (53.75, 9, 9), (65.75, 0, 0), (65.75, 9, 8)):
    e.line(m, x, m+0.25, y)
# 44: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(44.75, 8, 45, 8)
save(e, 729, 29)
