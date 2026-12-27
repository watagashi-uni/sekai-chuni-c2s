"""心泥夢(syndrome) MASTER"""
from song import *
from draft import path, span, trail
e = start()
source = load_pjsk(sys.argv[1])

# m8-70: the same key twice a 24th apart, often into a chord. Alternate
# inside/outside, ending opposite the other key on the centre repeats.
for bar, beats in ((8, (20,)), (19, (11, 14, 17)), (27, (14,)), (29, (5, 14)),
                   (32, (2, 5, 8, 11)), (33, (5, 14)), (37, (5, 8)), (38, (11,)),
                   (39, (14,)), (40, (2, 14, 23)), (41, (2, 23)), (53, (5, 14)),
                   (56, (2, 11)), (57, (5, 14)), (61, (5, 14)), (64, (2, 11)),
                   (65, (5, 14)), (70, (17, 20))):
    for beat in beats:
        t = e.t(bar) + 16 * beat
        a, = [n for n in e.c.notes if n.tick == t]
        b = e.note((t + 16) / 384, a.cell)
        x, w = a.cell, a.width
        if w == 6:
            left = bar == 56 and beat == 2 or any(
                n.tick == b.tick and n.cell < x for n in e.c.notes)
            a.cell, b.cell = (5, 8) if left else (8, 5)
            a.width = b.width = 3
        else:
            a.cell, b.cell = (x, x + 2) if x >= 8 else (x + w - 2, x + w - 4)
            a.width = b.width = 2

# m42: four centre taps lead out to a pair of stationary traces. Follow
# each guide to the edge and stay there for the last 24th, no reattack.
for g in source.longs:
    if g.kind == 'GUIDE' and g.tick // 384 == 42:
        pts = path(g)
        e.cut(g.tick / 384, 7)
        e.drop((g.tick + 32) / 384, pts[-1][1])
        e.c.longs.append(Long('SLD', pts))

# m42.5: the right hand lifts as the left finishes its slide, then they
# swap. m71: lift on the first and last of three left ups, 0.49 s apart.
e.air(42.5, 7)
e.air(71 + 1/3, 2)

# m74-76: plain taps lead into overlapping narrow traces every 81 ms.
# Stay down through both little shakes and the two left-hand answers.
# All five draft AIR lines here and at m77-79 start without an up flick.
e.c.lines = [l for l in e.c.lines if l.points[0][0] < e.t(74)]
e.clear(74 + 23/24, 76 + 1/384)
for first, last in ((-1, 10), (10, 12), (12, 22), (22, 24)):
    a, b = e.t(75) + 16 * first, e.t(75) + 16 * last
    e.slide(*[(n.tick / 384, *span(n.cell, n.width), n.tick in (a, b))
              for n in source.notes if n.tick == a and not n.trace or a < n.tick <= b and n.trace])

# m77-78: both hands drift along the guides. At the fork the broad
# right slide already reaches the right branch, so keep its head and
# continue it. Take the left branch with the hand on the original tap.
e.clear(77, 79.6)
for x in (4, 12):
    e.drop(78 + 14/24, x)
main, fork, right, left = [g for g in source.longs if g.kind == 'GUIDE' and g.tick >= e.t(77)]
r = e.long(77, 10)
r.points.extend(pt for pt in path(main) if pt[0] > e.t(77 + 23/24))
e.c.longs.append(Long('SLD', [pt for pt in path(main) if pt[0] <= e.t(77.75)] +
                      [(fork.tick, 4, 4, False)] + path(fork)[1:]))

# m79: just one tap before the split. Draw the extra branch until the
# left traces actually start, then hold them with a gold head.
e.c.longs.append(Long('SLD', path(right)))
e.c.crushes.extend(q for q in trail(left) if q.tick == left.tick)
e.hold(79 + 11/24, 79 + 14/24, 0, 4, ex=True)

# m77-79: the slower taps on these tracks also mark the rhythm. Show
# their ticks on the slides without introducing any more heads.
for slide in (r, e.long(77, 1), e.long(79, 13)):
    pts = {t: (x, w, v) for t, x, w, v in slide.points}
    for n in source.notes:
        if n.trace and slide.tick < n.tick < slide.last:
            x, w = span(n.cell, n.width)
            if (x < 8) == (slide.points[0][1] == 0):
                pts[n.tick] = (x, w, True)
    slide.points = [(t, *pts[t]) for t in sorted(pts)]
# m51: four rightward sweeps, each with a true centre tap
# after the first guide. Let the slide carry on and leave the
# centre attack to the left of its step, clear of the held hand.
for i in range(4):
    m = 51 + i/4
    e.drop(m, 1)
    e.drop(m + 1/8, 6)
    e.glide(5, (m, 0), (m + 1/8, 7), (m + 5/24, 11))
    e.add('CHR', m + 1/8, 5, 2)

# 4: carry the left flick straight up to the next tap.
e.line(4.5, 4, 4.75, 5)
# 23: hold both lifts up to the next chord.
e.line(23.5, 4, 23.625, 5)
e.line(23.5, 8, 23.625, 12)
# 26: carry the paired lifts over the gap to the two new heads.
e.line(26+1/12, 0, 26.25, 4)
e.line(26+1/12, 12, 26.25, 12)
# 29 and 33: alternate the flicks over the rests, starting on the left.
for m, x in ((29.625, 0), (33.625, 12)):
    e.line(m, x, m+0.125, x)
# 36: alternate the flicks over the rests, starting on the left.
for m, x, y in ((36.375, 4, 5), (36.625, 8, 7), (36.875, 4, 0)):
    e.line(m, x, m+0.125, y)
# 41 and 44: bring each raised hand back on its next tap after the gap.
for m, x in ((41+1/3, 8), (41+7/12, 4), (44.875, 0)):
    e.line(m, x, m+0.125, x)
# 45 and 47: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((45, 8), (47, 0)):
    e.line(m, x, m+0.25, x)
# 52: carry the right slide release straight up to the next slide.
e.line(52.5, 12, 52.75, 12)
save(e, 444, 31)
