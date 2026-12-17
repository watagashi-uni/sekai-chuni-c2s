"""クイーンオブハート MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m11 and 29: both hands travel in the same direction, one
# short stroke per guide. Keep the gold-side trace on that
# motion instead of requiring another strike 16-21 ms later.
for m, way in ((11, 'L'), (11.25, 'R'), (29 + 2/3, 'L'), (29 + 11/12, 'R')):
    t = e.t(m) + (6 if m < 12 else 8)
    for n in e.c.notes:
        if n.tick == t:
            n.kind, n.flick = 'FLK', way

# m16-17: the first trace is the unjudged slide end itself.
# Follow it out to the edge and lift only on the real flick.
# The other hand takes the second half independently.
for bar, x, dest, way in ((16, 1, 0, 'AUL'), (17, 12, 11, '')):
    l = e.long(bar+.5, x)
    e.cut((l.last)/384, l.points[-1][1])
    e.cut(bar+1, dest)
    l.points.append((e.t(bar+1), dest, 5, True))
    l.air = way
e.long(18 + 11/12, 12).ex = True

# m23-25: the sweep passes the middle head on its way left.
# The following pair goes into the centre from either side.
# m50 and 95 likewise point inwards. Protect the heads
# under the swipe, keeping the separate releases.
for m, x in ((23 + 11/24, 7), (23.5, 1), (25 + 1/24, 7), (95 + 1/32, 7)):
    e.long(m, x).ex = True
for m, x, way in ((23.4375, 9, 'L'), (25 + 1/48, 4, 'R'), (25 + 7/16, 9, 'L'),
                  (50 + 17/64, 4, 'R'), (50 + 49/64, 9, 'L'), (50 + 50/64, 7, 'L'),
                  (95 + 1/64, 4, 'R'), (95 + 1/64, 9, 'L')):
    e.note(m, x).flick = way

# m58: the rightward and leftward sweeps meet the two moving
# strips within 32 ms. Follow the two traces back out to the
# left flick as the other hand starts its own inward stroke.
for m, x, mid in ((58, 0, 3), (58.5, 11, 8)):
    e.cut(m, x)
    e.cut(m + 1/64, mid)
    l = e.long(m + 1/32, 8)
    l.points[:0] = [(e.t(m), x, 5, True), (e.t(m)+6, mid, 5, False)]
e.cut(58 + 31/64, 4)
e.cut(58.5, 1)
left = e.long(58, 1)
left.points.extend([(e.t(58.5)-6, 3, 5, False), (e.t(58.5), 0, 5, True)])
left.air = 'AUL'

# m85: the wide hits are on a pulsing slide. m90: the second
# arm has no head in PJSK. Protect its shared start.
for l in e.c.longs:
    if l.tick == e.t(90) and l.points[-1][1] == 0:
        l.ex = True

# m87/105/107: the fast guide ends on a genuine side flick
# opposite a fresh attack. Lift in that direction at its tip.
for bar, x, w, mid, dest, size, way in ((87, 5, 11, 3, 0, 4, 'AUL'),
                                      (105, 0, 11, 8, 11, 5, 'AUR'),
                                      (107, 5, 11, 3, 0, 5, 'AUL')):
    m = bar - 1/12
    e.cut(m, x)
    e.clear(m, bar + 1/384, ('FLK',))
    e.slide((m, x, w), (bar - 1/24, mid, size, False), (bar, dest, size), air=way)

# m110-117: the central gold tap leads into the right hold.
# The left hand drifts along the long guide as the beats slow
# and speed up. Mark each trace and keep the final two sweeps
# parallel, removing the false holds joining opposite hands.
e.clear(110.875, 117.25)
e.drop(117, 9)
e.drop(117 + 1/24, 6)
right = e.long(111 + 1/24, 12)
right.ex = True
right.points[:0] = [(e.t(110.875), 5, 6, True), (e.t(110 + 23/24), 8, 5, False)]
right.points.extend((n.tick, *span(n.cell, n.width), n.tick == e.t(117.125))
                    for n in source.notes if n.tick > e.t(117) and n.crit)
guide, = [g for g in source.longs if g.kind == 'GUIDE' and g.tick == e.t(111 + 1/24)]
steps = {t: span(x, w) for t, x, w, _ in guide.points}
e.slide(*[(t/384, x, w, t <= e.t(117) or t == guide.last)
          for t, (x, w) in sorted(steps.items())])
save(e, 592, 31)
