"""骸骨楽団とリリア MASTER"""
from song import *
e = start()
e.ground()
e.flow()
K = 1/384


def swap(m, key, old, new):
    """The strip that arrives and the one that leaves share their keys, but the
    second has a real head: it is the other hand's. The first ends on `old`,
    the second is struck in gold on `new`; two ticks away from the seam both
    have their own shape."""
    a, b = e.long(m, key, end=True), e.long(m, key)
    t = e.t(m)
    a.points = [p for p in a.points if p[0] < t - 2] + [(t - 2, *a.at(t - 2), False), (t, *old, True)]
    b.points = [(t, *new, True), (t + 2, *b.at(t + 2), False)] + [p for p in b.points if p[0] > t + 2]
    b.ex = True


# m9.25-11.75. Both hands strike the edges, meet in the middle 29 ms later and
# open out again into a flick. PJSK draws guides between the taps and the trace
# heads; one strip a hand, from the edge to the flick.
for m, mid in ((9.25, 3), (9.75, 8), (11.25, 8), (11.75, 3)):
    t = e.t(m)
    arms = sorted((l for l in e.c.longs if l.tick == t + 12 and l.points[0][1] == mid), key=lambda l: l.points[-1][1])
    e.clear(m, m + 12*K)
    for l, x in zip(arms, (0, 11), strict=True):
        l.points[:0] = [(t, x, 5, True)]
        l.ex = True

# m32.25. Sparks on the full-width strip.
for l in e.source.longs:
    if e.t(32.25) < l.tick < e.t(32.5) and l.points[0][2] < 2:
        (a, x, w, _), (b, y, v, _), (c, *_) = l.points
        a, b, c = a*K, b*K, c*K
        e.draw((a, x + w/2), (b, y), (c, x + w/2), (b, y + v), (a, x + w/2), color='BLK')

# m56.25, 64.25, 110.125, 118.125, 127.375. The hand that slid in goes back for
# the tap on its own side, the other one strikes the wide head and slides out.
# The draft made one strip of it, across the field.
for m, old, new in ((56.25, (5, 3), (8, 4)), (64.25, (8, 3), (4, 4)), (110.125, (8, 3), (4, 4)),
                    (118.125, (5, 3), (8, 4)), (127.375, (5, 3), (8, 4))):
    swap(m, 6 if old[0] == 5 else 9, old, new)
# m130.375. The same with a critical tap for a head.
e.cut(130.375, 4)
a = e.long(130.125, 1)
t = e.t(130.375)
b = Long('SLD', [(t, *a.at(t), True)] + [p for p in a.points if p[0] > t], ex=True, air=a.air)
a.points = [p for p in a.points if p[0] < t] + [(t, *a.at(t), True)]
a.air = ''
e.c.longs.append(b)
swap(130.375, 6, (5, 3), (8, 4))

# m70.75. A tap runs over the whole field along a guide, a trace every 1/32,
# and flicks off at the other edge, above the other hand's hold.
e.follow(70.75, 13)

# m82.75. The two strips open to the full width and end in an upward trace each.
e.clear(82.75, 82.76)
for l in e.c.longs:
    if l.last == e.t(82.75): l.air = 'AIR'

# m99-100.75. A backbone with its ribs: guides 6 ticks long across both strips.
for l in e.source.longs:
    if l.kind == 'GUIDE' and e.t(99) <= l.tick <= e.t(100.75):
        t, x, w, _ = l.points[0]
        e.draw((t*K, x), (t*K, x + w))

# m103.625. A tap stays down along a guide into the long hold. On m103.875 the
# left hand strikes and takes the hold over, the right one flicks away.
e.carry(103.625, 8, (103.875, 5, 6))
e.add('FLK', 103.875, 8, 8, flick='R')

# m136.625. The last hold bursts outwards in five traces within 29 ms: a sweep
# to either edge, and up.
e.clear(136.62, 136.65)
for key, air in ((2, 'AUL'), (13, 'AUR')): e.note(136.6562, key).air = air

# AIR lines, always from PJSK's own flicks to that hand's next key.
# m9, 11, 37, 45, 132: both hands fly apart and strike the edges. m50: both
# wait for the drop. m88-95: one hand holds the long strip, the other jumps.
# m100: off the backbone. m118-125: the strips swing from side to side and each
# hand waits in the air for its turn.
for m, x, m2, y in ((9, 2, 9.25, 2), (9, 13, 9.25, 13), (9.5, 2, 9.75, 2), (9.5, 8, 9.75, 13),
                    (11, 2, 11.25, 2), (11, 13, 11.25, 13), (11.5, 8, 11.75, 2), (11.5, 13, 11.75, 13),
                    (37, 2, 37.25, 2), (37, 13, 37.25, 13), (45, 2, 45.25, 2), (45, 13, 45.25, 13),
                    (50.125, 12, 51, 12), (50.25, 2, 51, 2),
                    (88.875, 2, 89.25, 2), (89.875, 13, 90.25, 13), (90.875, 2, 91.25, 2),
                    (92.875, 13, 93.25, 13), (93.875, 2, 94.25, 2), (94.875, 13, 95.25, 13),
                    (100.875, 2, 101.125, 5), (100.875, 8, 101.25, 9),
                    (118.875, 4, 119.375, 4), (119.375, 10, 119.875, 10), (119.875, 4, 120.375, 4),
                    (120.375, 12, 120.875, 12), (120.875, 2, 121.375, 2),
                    (122.875, 10, 123.375, 10), (123.375, 4, 123.875, 4), (123.875, 12, 124.375, 12),
                    (124.375, 2, 124.875, 2), (132.875, 2, 133.25, 2), (132.875, 13, 133.125, 13)):
    e.line(m, x, m2, y)
save(e, 768, 30)
