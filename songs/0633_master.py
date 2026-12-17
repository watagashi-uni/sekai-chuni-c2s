"""庭師のおはなしによると MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# m1: the three flashes have gold tap attacks but no judged
# slide heads or ends. Draw all the abrupt changes in width.
for m, key in ((1.375, 12), (1.625, 7), (1.875, 3)):
    e.drop(m, key)
    e.c.crushes.extend(trail(next(g for g in source.longs if g.tick == e.t(m))))

# m19: a plain tap walks right while the other hand holds.
# Mark the guide's beats and keep the independent left traces
# on the existing strip. m21: the short exit heads left.
e.c.lines.clear()
e.cut(19 + 7/64, 7)
e.cut(19 + 26/64, 13)
g, = [l for l in source.longs if l.kind == 'GUIDE' and l.tick//384 == 19]
# Keep a single width through the guide's quick last step.
e.glide(3, *((p[0]/384, x) for p, x in zip(g.points, (7, 8, 9, 11, 12), strict=True)))
e.note(21 + 53/64, 7).flick = 'L'

# m25 and 55: protect the gold swipes. m33, 78 and 94:
# the rapid traces oscillate in place, with a real side flick
# opening out at the end. Alternate directions until the lift.
for m, x in ((25.5, 1), (54.875, 1), (55.75, 14)):
    e.long(m, x).ex = True
e.long(54.875, 1).air = 'AUL'
for m, key, way in ((33.75, 12, 'R'), (78.75, 4, 'L'), (94.75, 12, 'R')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick < e.t(m+.25):
            odd = (n.tick - e.t(m)) // 12 % 2
            n.flick = 'L' if odd == (way == 'R') else 'R'
    e.kind(m+.25, key, 'CHR')
    e.air(m+.25, key, 'AU'+way)

# m41: three ups in 139 ms before the stop, too short for a
# line. Rub the first two and lift on the last. m48: start the
# headless strip in gold under its wide critical trace.
e.note(41 + 7/16, 11).flick = 'L'
e.kind(41.5, 11, 'CHR')
e.air(41.5, 11)
e.long(48.75, 11).ex = True

# m63-64: a short guide runs into the left head. Meanwhile
# the right strand turns in and returns via three traces.
# Follow its full path, leaving the left-hand pulses intact.
e.long(64, 1).ex = True
e.clear(64, 64.32, ('FLK',))
r = e.long(63, 13)
r.points.extend((n.tick, *span(n.cell, n.width), True) for n in source.notes
                if e.t(64) < n.tick <= e.t(64.3125) and n.trace and n.cell > 6)

# m83-84 and 100: taps and a short hold overlap the wide
# strip in PJSK. At m87-88 each outside up releases the
# preceding strip. Strike only the fresh tap beside that release
# and widen it to the original outline over the next two ticks.
for m, x in ((87.5, 12), (87.75, 1), (88.5, 1), (88.75, 12)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'
for m in (87.5, 87.75, 88, 88.5, 88.75):
    n = e.note(m, 7)
    e.cut(m, 7)
    l = e.long(m, 7)
    a, x, w, _ = l.points[0]
    l.points[:1] = [(a, n.cell, n.width, True), (a+2, x, w, False)]
    l.ex = True

# m92: a continuous narrow run crosses the independent short
# slide at 92.625. That slide ends on the missing middle step.
e.drop(92.5, 1)
e.drop(92 + 21/32, 7)
run = [(n.tick/384, *span(n.cell, n.width), n.tick in (e.t(92.5), e.t(92.8125)))
       for n in source.notes if n.trace and e.t(92.5) <= n.tick <= e.t(92.8125)]
run.insert(4, (92.625, 5, 3, False))
e.slide(*run, ex=True)

# m101: right lifts on the release and again at the outside.
# The last three flicks move to the left hand, first and last up.
e.long(100, 13).air = 'AUR'
e.air(101 + 2/3, 1, 'AUR')
save(e, 633, 31)
