"""厨病激発ボーイ MASTER"""
from song import *
from draft import span, path
e = start()
source = load_pjsk(sys.argv[1])


def traces(a, b):
    return [n for n in source.notes if n.trace and e.t(a) < n.tick <= e.t(b)]


def lead(m, key, dest, middle):
    tap = e.note(m, key)
    e.c.notes.remove(tap)
    dest.kind, dest.ex = 'SLD', True
    dest.points[:0] = [(tap.tick, tap.cell, tap.width, True), middle]

# m4 and 16. Both sides converge in eight ticks. Release the
# short hold through its trace, taking the gold tap through the
# opposite one to the centre hold. One lift at the common tip.
for m, x, y in ((4.625, 0, 11), (16.625, 11, 0)):
    a, b = (3, 8) if x == 0 else (8, 3)
    old = e.long(m, x, end=True)
    old.kind, old.ex = 'SLD', True
    old.points.append((e.t(m) + 4, a, 5, True))
    e.clear(m + 4/384, m + 8/384)
    lead(m, y, e.long(m + 8/384, 7), (e.t(m) + 4, b, 5, False))

# m9.5. The full-width traces 1/32 apart are one continuous
# rub. Take a stroke every sixteenth alternating sides, then
# an up flick. Each stroke covers two traces, accounting for
# the six intervening traces in compare.
e.clear(9.5, 9.89)
for i in range(5):
    e.add('FLK', 9.5625 + i/16, 5 * (i % 2), 11)
e.add('CHR', 9.875, 0, 16, air='AIR')

# m11.75. Both hands flick out together. The immediate wide hit
# stays grounded because it is only 0.158 s later.
e.long(11.5, 13).air = 'AUR'
e.air(11.875, 7, '')

# m19. A plain trace crosses the stationary slide from left to
# right three times. Keep the turns on the ground. The two ups
# a moment after the release use both hands, so lift there.
guide = next(g for g in source.longs if g.kind == 'GUIDE' and g.tick == e.t(19))
e.clear(19, 19.8)
e.slide(*((t/384, *span(x, w)) for t, x, w, _ in guide.points), ex=True)
e.kind(19.875, 1, 'CHR')
e.air(19.875, 1)

# m21.5. The right tail leads into fourteen more ups on the same
# seven keys. Left takes the whole accompaniment. Use the line's
# action alone on the last up at 22.5. Stay outside the two taps
# that move right as far as key 12.
e.c.lines = [l for l in e.c.lines if l.points[0][0] == e.t(21.5)]
e.clear(21.6, 22.51, ('FLK',))
e.cut(22.5, 13)
e.action_span(22.5, 12, 4)
for n in traces(21.5, 22.46):
    if n.flick == 'U':
        e.plates((n.tick/384, *span(n.cell, n.width), 5))

# m26 and 28. The crossing tail and the last hit are on one
# hand, with the centre hit on the other. Mirror all three lifts.
e.air(26.25, 6, 'AUR')
e.long(28.125, 13, end=True).air = 'AUL'

# m32, 47, 55, 58 and 63. A gold tap reaches the next strip
# in 0.04-0.06 s. Use it as the head, taking in the trace on
# the way. Keep the separate outside hits and every shake.
for m, x, y, step in ((32, 7, 13, 6), (32.375, 13, 7, 6), (32.75, 7, 13, 6),
                      (47, 7, 1, 8), (55, 7, 13, 8), (58, 7, 1, 8),
                      (58 + 2/3, 7, 1, 8), (63, 7, 1, 8)):
    t = e.t(m) + step
    mid = e.note(t/384, 9 if m < 33 else 7, ('CHR',))
    e.c.notes.remove(mid)
    lead(m, x, e.long((t + step)/384, y), (t, mid.cell, mid.width, False))

# m37.5. A trace sweeps up to the right. At 38, 81 and 85
# the single gold tap splits immediately into two held flicks.
sweep = e.long(37.5, 2)
sweep.ex, sweep.air = True, 'AIR'
for m in (38, 81, 85):
    e.clear(m, m + .03)
    for x, mid, k in ((5, 3, 2), (8, 8, 13)):
        l = e.long(m + 1/32, k)
        l.kind, l.ex = 'SLD', True
        l.points[:0] = [(e.t(m), x, 3, True), (e.t(m) + 6, mid, 5, False)]

# m49.958. Continue the held left keys through the rightward
# swipe with the side flick on its tip. At 59 the next shaking
# strip has its own attack at 59.125.
for m, k, end, extra in ((49.958333, 2, 50.041667, 3), (59, 2, 59.104167, 3)):
    l = e.long(m, k, end=True)
    e.drop(m + 8/384, extra)
    l.kind = 'SLD'
    if m < 50:
        for n in traces(m, end):
            l.points.append((n.tick, *span(n.cell, n.width), n.tick == e.t(end)))
        l.air = 'AUR'
    else:
        # 59: release the first shaking strip on its original beat.
        # Flick across all five marks into the second yellow head.
        for n in traces(m, end):
            e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='R')
e.long(59.125, 13).ex = True
for m, k in ((61, 12), (61 + 5/12, 2), (68, 14)):
    e.long(m, k).ex = True

# m73-79. Each long curve links two plain traces with no lift.
# Alternate the gold slides as the next hand starts, preserving
# the off-hand swipes in 73, 77 and 78.
for g in source.longs:
    if g.kind == 'GUIDE' and e.t(73) <= g.tick < e.t(79):
        e.cut(g.tick/384, span(*g.points[0][1:3])[0])
        e.cut(g.last/384, span(*g.points[-1][1:3])[0])
        pts = path(g)
        pts[-1] = (*pts[-1][:3], True)
        e.c.longs.append(Long('SLD', pts, ex=True))

# m83-84. The right edge stays down as the guide opens and
# closes beside the changing left taps. Follow the second pulse
# exactly, flicking both hands together at 84.75.
for m in (83, 84.5):
    g = next(l for l in source.longs if l.kind == 'GUIDE' and l.tick == e.t(m))
    e.cut(m, 14)
    e.clear(m, g.last/384 + .01, ('FLK',))
    pts = path(g)
    pts[-1] = (*pts[-1][:3], True)
    e.c.longs.append(Long('SLD', pts, air='AIR' if m == 84.5 else ''))

# m93. Two separate gold pickups lead right while left holds.
# The left tail then sweeps right in 0.079 s. Take the flick
# at the end of that motion rather than before it.

# The other hand rubs to the right twice, over and then beside
# the strip. Keep the real attacks and every narrow trace.
e.clear(93, 93.05)
e.add('CHR', 93, 5, 6)
for n in traces(93, 93 + 16/384):
    e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='R')
e.long(93.25, 4).points.insert(1, (e.t(93.25) + 4, 4, 5, False))
e.swipe(93.25, 4, 'R', head='CHR')
e.drop(93.520833, 5)
left = e.long(93, 1)
for n in traces(93.5, 93.5625):
    left.points.append((n.tick, *span(n.cell, n.width), n.tick == e.t(93.5625)))

e.long(93, 1).ex = True
# 93.75-94.25: the inside hand switches on each double hit.
# The other tap and its two lifts stay where they are.
for m in (93.75, 94.125): e.swipe(m, 12, 'L', head='CHR')
for m in (93.875, 94.25): e.swipe(m, 2, 'R', head='CHR')
# m94.5. Both hands close in and open twice, every 20 ms.
# Follow each side on the ground, splitting the wide shared
# traces in two. Lift on the outside pair, clear of the next up.
e.clear(94.5, 94.76)
e.drop(94.5, 2)
e.drop(94.59375, 10)
runs = [[], []]
for t in range(e.t(94.5), e.t(94.75) + 1, 6):
    pair = sorted(span(n.cell, n.width) for n in source.notes if n.tick == t)
    if len(pair) == 1:
        x, w = pair[0]
        pair = [(x, 8 - x), (8, x + w - 8)]
    for run, (x, w) in zip(runs, pair):
        run.append((t/384, x, w, t in (e.t(94.5), e.t(94.75))))
for run in runs:
    e.slide(*run, ex=True, air='AIR')

# 30: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(30.75, 0, 31, 0)
# 33: keep both hands up from the slide releases to the next pair of
# hits.
e.line(33.5, 0, 33.75, 0)
e.line(33.5, 8, 33.75, 8)
# 38, 45, 84 and 85: keep both hands up from the lifts to the next pair
# of hits.
for m, x, y in ((38.25, 0, 0), (38.25, 11, 7), (45.25, 0, 0), (45.25, 11, 12), (84.75, 0, 5),
                (84.75, 8, 8), (85.25, 0, 5), (85.25, 11, 11)):
    e.line(m, x, m+0.25, y)
# 50: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(50.5, 11, 50+5/6, 12)
# 92: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(92.25, 0, 92.5, 0)
e.line(92.25, 11, 92.5)
save(e, 581, 32)
