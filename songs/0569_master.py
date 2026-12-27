"""シークレット・シーカー MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 2 and 4: lift the free hand over the opposite arc.
for m, k, end in ((2.875, 10, 8), (4.875, 5, 6)):
    e.kind(m, k, 'CHR')
    e.line(m, k, m + .375, end)

# 17: the second strip has no pickup. Share the six keys
# at the split instead of retriggering the entire held area.
# Keep the right hand free until it has left the outside tip.
left = e.long(17.375, 6)
right = e.long(17.5, 8)
t = e.t(17.5)
for l, x in ((left, 5), (right, 8)):
    i = next(i for i, q in enumerate(l.points) if q[0] == t)
    l.points[i:i+1] = [(t, x, 3, True), (t + 2, *l.at(t + 2), False)]
    l.ex = True
left.points.insert(1, (t - 2, 5, 6, False))
# 33 and 74: the other two shared starts split immediately.
for l in e.c.longs:
    if l.tick in (e.t(33.875), e.t(74.875)):
        x = 5 if l.points[-1][1] == 0 else 8
        l.points[:1] = [(l.tick, x, 3, True), (l.tick + 2, *l.at(l.tick + 2), False)]

# 36: the right curve is already held. Follow the entire
# left trace through the three returns. The first lift is
# at the end, simultaneous with the other hand.
e.clear(36.125, 36.9375)
e.slide((36.125, 0, 4), (36.25, 5, 4), (36.375, 0, 4),
        (36.5, 5, 6), (36.625, 0, 5), (36.75, 5, 6),
        (36.875, 0, 7), ex=True, air='AIR')

# 54: the five growing triplets barely move beside the
# next hit. Keep the original pickups, without rubbing.
e.clear(54.25, 54.875)
for i, (x, mid, y, w) in enumerate(((7, 8, 9, 3), (5, 4, 3, 4), (7, 8, 9, 5),
                                    (3, 1, 0, 5), (7, 8, 9, 7))):
    m = 54.25 + i/8
    e.glide(w, (m, x), (m + 1/24, mid), (m + 1/12, y), ex=i >= 2)
e.line(54.875, 7, 55.625, 8)

# 69 and 71: alternate hands on the two broad side accents.
# 78.5: the right hand lifts once before the narrowing trill.
# Start the trill on the left so the right can return in 167 ms.
e.air(69.75, 7, 'AUR')
e.air(71.75, 7, 'AUL')
# 70: brush through the middle trace of each outward sweep.
for m, x, w, d in ((70.25, 3, 4, 'L'), (70.5, 8, 5, 'R'), (70.75, 3, 7, 'L')):
    e.add('FLK', m + 1/96, x, w, flick=d)

# 79: the last strip sweeps right into a trace head. Put
# the other hand on the left trace, with both entering the
# crossing directly instead of striking again in 21 ms.
e.clear(79.25, 79.28125, ('FLK',))
r = e.long(79.25, 8, end=True)
a = e.long(79.28125, 13)
r.points += [(e.t(79 + 17/64), 11, 5, False)] + a.points
e.c.longs.remove(a)
l = e.long(79.28125, 1)
l.points.insert(0, (e.t(79 + 17/64), 0, 5, True))
l.ex = True

# 6 and 7: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((6.875, 0, 0), (7.375, 9, 12)):
    e.line(m, x, m+0.25, y)
# 18 and 22: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((18.25, 9, 12), (22.25, 9, 9)):
    e.line(m, x, m+0.25, y)
# 20: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(20.75, 0, 21.125, 3)
# 30: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(30, 0, 30.375, 0)
# 38-42: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((38.375, 0, 4), (38.875, 8, 12), (40.375, 11, 8), (41.875, 9, 7), (42.875, 0, 4)):
    e.line(m, x, m+0.25, y)
# 75: hold both flicks up to the next chord.
e.line(75.5, 0, 75.75, 0)
e.line(75.5, 8, 75.75, 11)
save(e, 569, 30)
