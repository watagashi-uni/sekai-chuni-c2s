"""SAN値直葬 MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])


def from_tap(l, tap):
    # m54-90: a wide pickup sometimes spans a strip about to
    # end AND a new one on the opposite side. Start on the new
    # strip itself. A widened head would swallow the other hand's
    # attack when the two strips are joined.
    t, x, w, _ = l.points[0]
    l.ex = l.ex or tap.kind == 'CHR'
    other_side = t/384 in (54.6875, 55.25, 55.8125, 56.375, 58.125,
                           62, 62.5, 69.5, 70, 70.5, 77.5, 79.5, 80,
                           80.5, 81.75, 83, 85.5, 87.5, 88, 88.5,
                           89.75, 90.75)
    if not other_side and (x, w) != (tap.cell, tap.width):
        l.kind = 'SLD'
        l.points[0] = (t, tap.cell, tap.width, True)
        l.points.insert(1, (t + 2, x, w, False))
    e.c.notes.remove(tap)


# m5-8. Each centre hit starts one unheaded slide. In m9-12 the
# same hits are independent accents on an already moving slide.
for m in (5.6875, 6.3125, 6.6875, 7.6875, 8.3125, 8.6875):
    from_tap(e.long(m, 7), e.note(m, 7))

# m18.5. A full gold up followed by 32 full ups on traces.
# Keep the hand moving on one line, a plate for each repeat.
# The entire next measure is empty and the scroll is steady.
e.clear(18.51, 19.01, ('FLK',))
e.line(18.5, 7, 19)
for n in source.notes:
    if e.t(18.5) < n.tick <= e.t(19) and n.trace and n.flick == 'U':
        e.plates((n.tick/384, *span(n.cell, n.width), 5))

# m20.625. Lift at the end of the sweep. The guides in m22-27
# come in from alternating sides, so each pair of swipes follows
# its own hand towards the middle.
e.long(20.625, 13).air = 'AIR'
for m in (22.75, 24.75, 26.75):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m + .25):
            n.flick = 'L' if n.tick <= e.t(m + .125) else 'R'

# m30-37. The rapid ups travel the field twice under one hand.
# Keep contact through each turn and flick out at the last tip.
# The later 336 BPM sweeps have the same side flick on return.
for m, key, air in ((30.5, 13, 'AUR'), (32.5, 2, 'AUL'), (34.5, 2, 'AUL'),
                    (36.5, 13, 'AUR'), (100.5, 13, 'AUR'), (116.5, 2, 'AUL')):
    l = e.long(m, key)
    l.ex, l.air = True, air

# m42.75. The wide tap starts the short leftward run. Keep the
# other centre hits where the opposite slide is passing through.
from_tap(e.long(42.75, 6), e.note(42.75, 6))

# m51. Alternate the free side at the full hit, leaving the
# intervening strikes down. Keep the final up over the break
# without any extra plates. At 60.25 the outside tap swaps
# sides, freeing a different hand for each of the two ups.
for m in (51, 51.25, 51.625, 60.25):
    e.air(m, 8)
e.line(51.875, 7, 53)

# m54-58. The wide accents take over the next short strip.
# Keep each release independent and the original shaking steps.
for m, k in ((54.6875, 8), (55.25, 7), (55.8125, 10), (56.375, 4), (58.125, 5)):
    from_tap(e.long(m, k), e.note(m, k))

# m61-76. Each alternating strip starts just after a gold attack.
# Use that width on entry. Absorb the gold trace if it marks the
# same keys as the preceding release. Wider opposite hits remain.
for m, k in ((63, 9), (63.5, 3), (71, 4), (71.5, 10)):
    e.cut(m, k)

# m68.5 and 84.5. A single full tap starts two different holds.
# Give each half to its own branch. The left side lifts first.
for m in (68.5, 84.5):
    e.cut(m, 7)
    for k, x in ((2, 0), (13, 8)):
        tap = Note('CHR', e.t(m), x, 8)
        e.c.notes.append(tap)
        from_tap(e.long(m, k), tap)

# m61-121. Leave the taps over moving strips intact. Only the
# actual pickup of each headless stretch belongs to its head.
for l in e.c.longs:
    m = l.tick/384
    if not 61.5 <= m < 123 or m in (68.5, 84.5) or 99 <= m < 100 or 115 <= m < 116:
        continue
    starts = [g for g in source.longs if g.kind != 'GUIDE' and not g.head and
              0 <= g.tick - l.tick <= 1 and span(*g.points[0][1:3]) == l.points[0][1:3]]
    if not starts:
        continue
    taps = [n for n in source.notes if n.tick == l.tick and not n.trace and not n.flick]
    if len(taps) == 1:
        from_tap(l, e.note(m, span(taps[0].cell, taps[0].width)[0]))

# m78-79 and 86-87. The full taps also start shrinking trails
# on the free side. Follow every trace instead of skipping the
# middle of the sweep where it passes the held hand. At 93-121
# the same gesture repeats on the faster pulse.
for base in (78, 86):
    for i in range(3):
        m = base + i/2
        right = (i % 2 == 0) == (base == 78)
        e.clear(m, m + .1, ('FLK',))
        if i:
            e.cut(m, 7)
        else:
            body = e.long(m, 7)
            body.points[0] = (body.tick, 0 if right else 8, 8, True)
        run = [n for n in source.notes if n.trace and e.t(m) < n.tick <= e.t(m) + 36]
        e.slide((m, 8 if right else 0, 8),
                *((n.tick/384, *span(n.cell, n.width), n == run[-1]) for n in run), ex=True)
for m in (93.5, 94.5, 95.5, 97.5, 101.5, 102.5, 104.5, 109.5, 110.5, 111.5, 113.5, 117.5, 118.5, 120.5):
    run = [n for n in source.notes if n.trace and e.t(m) < n.tick <= e.t(m) + 36]
    e.clear(m, m + .1)
    # m93/97/101 and m109/113/117: a full hit comes on the
    # centre slide. Carry its shrinking side through a step and
    # put the fresh gold accent on the free outer five keys.
    x, w = 0, 16
    if m in (93.5, 97.5, 101.5, 109.5, 113.5, 117.5):
        x, w = span(run[0].cell, run[0].width)
        e.add('CHR', m, 0 if x else 11, 5)
    e.slide((m, x, w), *((n.tick/384, *span(n.cell, n.width), n == run[-1]) for n in run), ex=True)

# m99 and 115. The full gold tap divides between a new held
# half and the opposite up trace. Keep all four changes of hand
# without adding a swipe on the preceding release.
for base in (99, 115):
    for i in range(4):
        m = base + i/4
        e.clear(m, m + .01)
        l = next(l for l in e.c.longs if l.tick == e.t(m))
        l.ex = True
        up = next(n for n in source.notes if n.tick == l.tick and n.flick == 'U')
        e.add('CHR', m, *span(up.cell, up.width), air='AIR')

# m91-92: after the first gold attack, each group starts on a
# trace beside the outside lift. Swipe through without a new press.
e.long(91, 7).ex = True
for m in (91.5, 92, 92.5): e.swipe(m, 1, 'R')
# m107-108 and 123: the moving hand has its own gold attack.
# Each short inward rake is one motion on the floor.
for m in (107, 108, 123, 123.5): e.swipe(m, 12, 'L', head='CHR')
for m in (107.5, 108.5, 123.25, 123.75): e.swipe(m, 3, 'R', head='CHR')

# m124-129. Each 3-tick staircase reaches its own short hold.
# Start at the real tap, or at the first trace after a release.
# Stay down through the directional traces and stop separately
# on each side. The last hold overlaps three outward flicks on
# the free side, which keep their own attacks.
e.c.longs = [l for l in e.c.longs if l.tick < e.t(124)]
e.clear(124, 132)
for base in (124, 126, 128):
    for i in range(6):
        m = base + i/4
        run = [n for n in source.notes if e.t(m) <= n.tick <= e.t(m) + 12]
        hold = next(g for g in source.longs if g.tick == e.t(m) + 12)
        steps = [(n.tick/384, *span(n.cell, n.width), n in (run[0], run[-1])) for n in run]
        e.slide(*steps, (hold.last/384, *span(*hold.points[-1][1:3])), ex=True)
    for i in range(3):
        m = base + 1.5 + i*3/16
        run = [n for n in source.notes if e.t(m) <= n.tick <= e.t(m) + 6]
        e.slide(*((n.tick/384, *span(n.cell, n.width), n in (run[0], run[-1])) for n in run),
                ex=True, air='AUL' if base != 126 else 'AUR')

# m130-131. Each new pickup overlaps the previous strip for three
# ticks. Show the change of side as a step, then pass through the
# original tip on the return. Keep the independent flicks farther
# out. Only the last sweep goes all the way to the left and lifts.
points = []
for tap in [n for n in source.notes if n.tick >= e.t(130) and not n.trace]:
    t = tap.tick
    run = [n for n in source.notes if t <= n.tick <= t + 12]
    if points:
        end, x, w, _ = points.pop()
        assert end == t + 3
        # Keep the original gold hit on the three keys
        # outside the held strip. The turn itself is a relay.
        e.add('CHR', t/384, 13 if x == 8 else 0, 3)
        points.extend([(t - 3, x, w, False), (t, x, w, True), (end, x, w, False)])
    else:
        points.append((t, *span(tap.cell, tap.width), True))
    last = run[-1]
    if t == e.t(131.875):
        points.extend([(t + 6, 5.333, 5, False), (t + 9, 2.667, 5, False), (last.tick, 0, 5, True)])
        continue
    hold = next(g for g in source.longs if g.tick == t + 9)
    x, w = span(*hold.points[-1][1:3])
    start, left, _, _ = points[-1]
    for n in run[1:-2]:
        u = (n.tick - start) / (t + 9 - start)
        points.append((n.tick, round(left + (x - left)*u, 3), w, False))
    end = hold.last if hold.end else next(g.last for g in source.longs if g.tick == hold.last and g.end)
    points.extend([(t + 9, x, w, True), (end, x, w, False)])
    e.add('FLK', last.tick/384, *span(last.cell, last.width), flick=last.flick)
e.c.longs.append(Long('SLD', points, ex=True, air='AUL'))

# 20: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((20, 0, 4), (20.25, 9, 9)):
    e.line(m, x, m+0.25, y)
# 20: carry the left slide release straight up to the next tap.
e.line(20.75, 1, 21, 0)
# 56: carry both lifts to the right in parallel across the rest.
e.line(56, 0, 56.1875, 1)
e.line(56, 8, 56.1875, 9)
save(e, 647, 32)
