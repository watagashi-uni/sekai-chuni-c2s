"""クローバー♧クラブ -C♧C- MASTER"""
from song import *
e = start()
e.ground()
e.flow()
P = e.source


def swap(m, key, old, new, tick=0):
    """Two strips meet on the same keys, but the second is struck by the other
    hand. The first ends on `old`, the second starts beside it on `new`. Both
    have their own shape again two ticks away from the seam."""
    a, b = e.long(m, key, end=True), e.long(m, key)
    t = e.t(m)
    a.points[-1:] = [(t - 2, *a.at(t - 2), False), (t, *old, True)]
    b.points[:1] = [(t, *new, True), (t + 2, *b.at(t + 2), False)]
    b.ex = True


# m5.75, 33.75. Two strips flicker against each other inside the same edges,
# only the wide one is struck. m5.75 is held along the guide and lifts on m6.
e.c.longs = [l for l in e.c.longs if l.points[0][:3] not in ((e.t(5.75), 1, 4), (e.t(33.75), 11, 4))]
e.c.crushes = [z for z in e.c.crushes if not e.t(5.8) < z.tick < e.t(6)]
e.guide_up(5.875, 0, 6)

# m7.125. The right hand brushes out of the strip it holds, the left one
# strikes the next full-width half.
e.cut(7.125, 12)
a = e.long(7.125, 9, end=True)
a.points[-1:] = [(a.last - 2, *a.at(a.last - 2), False), (a.last, 8, 4, True)]

# m12, 20. Strips run to the centre and a critical one is struck there and
# runs on. The first hand has to go back to the edge for the next strip.
for m in (12.125, 12.375): swap(m, 6, (5, 3), (8, 3))
for m in (20.125, 20.375): swap(m, 9, (8, 3), (5, 3))

# m9.75. The critical tap that opens the closing guide on the right.
e.long(9.75, 15).ex = True
# m49.75. The same, but the traces at the edges flick up.
e.guide_up(49.75, 0, 50)
e.guide_up(49.75, 15, 50)

# m21.75, 49.25, 76.25, 76.75, 81.27. The hands leave the end of a strip with
# two or three flicks 15 to 22 ms apart. The outermost is the swipe, the
# others are still over the strip.
e.cut(21.7396, 9)
e.cut(21.75, 9)
for m in (49.25, 76.2604, 76.7604, 81.2656):
    e.cut(m, 3)
    e.cut(m, 12)
# m23.76. The strip already lifts to the right here.
e.cut(23.7656, 6)

# m36.27, 36.77, 37.52. A critical trace 20 ms after the gold key next to it.
for m, key, way in ((36.2656, 12, 'R'), (36.7656, 2, 'L'), (37.5182, 8, 'L')): e.flick(m, key, way)
# m37.25. PJSK wipes the strip from one colour to the other. One hold.
e.drop(37.5, 5)
l = e.long(37.25, 0)
l.kind, l.points = 'HLD', [l.points[0], (e.t(37.75), 0, 7, True)]

# m51.13. Traces 1.3 keys and 58 ms apart, as at m55.19: pushed along, not brushed.
e.follow(51.125, 8)
# m65. Everything runs down to the left.
for m, key in ((65, 8), (65.125, 11), (65.25, 8)): e.flick(m, key, 'L')

# m77.5. Both hands sweep from the edges into the middle.
e.drop(77.5, 0)
e.clear(77.505, 77.57)
e.add('TAP', 77.5, 0, 4)
for m, x, y, w in ((77.53125, 3, 9, 4), (77.5625, 5, 8, 3)):
    e.add('FLK', m, x, w, flick='R')
    e.add('FLK', m, y, w, flick='L')

# m34, 38, 42, 46, 66, 70, 74, 78. The four suits of a pack of cards on the
# held notes: diamond, spade, club, heart. The outlines, in PJSK's places.
bars = [(a, a + 1.8) for a in (34, 38, 42, 46, 66, 70, 74, 78)]
e.c.crushes = [z for z in e.c.crushes if not any(e.t(a) <= z.tick < e.t(b) for a, b in bars)]
for l in P.longs:
    m = l.tick/384
    if l.kind != 'SLD' or l.head or l.end or not l.ex or not any(a < m < b for a, b in bars): continue
    q = [(t/384, x, x + w) for t, x, w, _ in l.points]
    if (m*64) % 1 or 1.5 < min(b - a for _, a, b in q[:2]) and len(q) != 2 and len(q) != 4: continue
    others = [o for o in P.longs if o is not l and o.kind == 'SLD' and not o.head and not o.end and o.ex and 0 < o.tick - l.tick <= 25]
    if any(0 <= l.tick - o.tick <= 25 and o is not l for o in P.longs if o.kind == 'SLD' and not o.head and not o.end and o.ex): continue
    if others:      # the heart: a point that opens, and two round tops
        (t, a, b), (u, c, d) = q[:2]
        top, mid = others[0].last/384, (c + d)/2
        r = (mid - c)/3
        e.draw((u, c), (t, a), (t, b), (u, d), (top, d - r), (top, mid + r), (u, mid), (top, mid - r), (top, c + r), (u, c), color='BLK')
    else:
        for side in (1, 2): e.draw(*((k[0], k[side]) for k in q), color='BLK')
        for k in (q[0], q[-1]): e.draw((k[0], k[1]), (k[0], k[2]), color='BLK')
# m69.5. Five sparks fly off the hold as the left hand brushes into it.
for l in P.longs:
    if l.kind == 'HLD' and not l.head and e.t(69.5) < l.tick < e.t(69.7):
        x = l.points[0][1] + l.points[0][2]/2
        e.draw((l.tick/384, x), (l.last/384, x), color='BLK')

# AIR lines, always from PJSK's own lifts to that hand's next key.
# m6, 10.9, 14.9, 35.75, 39.75, 67, 71, 77: the hands go up together.
# m17: right, left, right in turn. m29: the left hand climbs three steps.
e.line(6, 0, 6.25, 0)
for m, x, m2, y in ((10.875, 0, 11.125, 0), (10.875, 8, 11.125, 8), (14.875, 0, 15.125, 4), (14.875, 8, 15.125, 12),
                    (16.875, 12, 17.125, 12), (17.125, 0, 17.375, 0), (17.375, 12, 17.625, 12),
                    (29.25, 2, 29.5, 4), (29.5, 4, 29.75, 5), (29.75, 5, 30, 1),
                    (35.75, 4, 36.125, 6), (35.75, 12, 36, 10), (39.75, 1, 40, 5), (39.75, 9, 40.125, 12),
                    (67.25, 1, 67.5, 4), (67.25, 12, 67.5, 9), (67.75, 1, 68, 1), (67.75, 12, 68, 13),
                    (71.25, 1, 71.5, 4), (71.25, 12, 71.5, 9), (71.75, 1, 72, 1), (71.75, 12, 72, 13),
                    (77.25, 1, 77.5, 1), (77.25, 12, 77.5, 13)):
    e.line(m, x, m2, y)
save(e, 771, 29)
