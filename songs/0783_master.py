"""ULTIM@TE☆BE∀M!! MASTER"""
from song import *
from draft import path, span, trail
e = start()
source = load_pjsk(sys.argv[1])
T = e.t


def heads(m):
    return [l for l in e.c.longs if l.tick == T(m)]


def taps(m, end):
    return [n for n in source.notes if T(m) <= n.tick < T(end)]


def point(n, visible=False):
    return n.tick, *span(n.cell, n.width), visible


def ground(ns, ex=True, air=''):
    pts = [point(n, i in (0, len(ns) - 1)) for i, n in enumerate(ns)]
    e.c.longs.append(Long('SLD', pts, ex=ex, air=air))


def gold(m, key):
    e.cut(m, key)
    e.long(m, key).ex = True


def lift(m, key, way='AIR'):
    n = e.note(m, key, ('FLK',))
    n.kind, n.air, n.flick = 'CHR', way, ''

# 0.25, 25.25, 32.625, 34.625, 42.5, 54 and 80.5: each guide
# starts on a grounded tap, trace or release. The hands move through
# the actual traces below. Only the separate up flicks initiate lines.
assert len(e.c.lines) == 9
e.c.lines.clear()

# 0.25 and 80.5: the two hands cross on the ground. The slide from
# the right lifts left at the end. The other takes the next left flick.
for m in (.25, 80.5):
    e.cut(m, 1)
    e.cut(m + .25, 13)
    ground(taps(m, m + .26))
    e.long(m, 12).air = 'AUL'

# 5-8.5: the same right-side up flick repeats every sixteenth over a
# headless taper. Carry that taper in the air. Each plate follows a real
# up trace, entirely clear of the left-hand hits in the next 250 ms.
# Restore their original widths now that the overlapping FLKs are gone.
e.drop(5, 8)
e.clear(5, 8.5, ('FLK',))
e.line(5, 9, 8.5)
e.c.lines[-1].points[-1] = (T(8.5), 12, 4, 5.0, True)
for n in taps(5.01, 8.5):
    x, w = span(n.cell, n.width)
    if not n.trace:
        e.place(n.tick/384, 1, x, w)
        continue
    assert n.flick == 'U'
    assert all(sum(span(h.cell, h.width)) <= x for h in source.notes
               if n.tick <= h.tick <= n.tick + 96 and not h.trace)
    e.plates((n.tick/384, x, w, 5))

# 10.25: finish the sweep with the original outward flick.
e.long(10.25, 13, end=True).air = 'AUR'

# 14.625: the tap expands under a stationary finger. Follow each
# width to the full up flick before the leap. Keep the other hand's
# tap at 14.6875 independent and lift on the isolated trace at 16.875.
e.cut(14.625, 8)
e.clear(14.625, 15, ('FLK',))
ground([n for n in taps(14.625, 15.01) if n.trace or n.tick == T(14.625)], False, 'AIR')
lift(16.875, 8)
e.long(18.25, 2, end=True).air = 'AIR'

# 18.5: one short left pulse and a longer right strip that leaps left,
# waits, leaps right and finally flicks up on the left. Restore the two
# missing links. The critical trace at 18.6875 is under both fingers.
gold(18.5, 3)
gold(18.6875, 10)
e.cut(18.5, 12)
e.cut(18.6875, 3)
l = e.long(18.5, 12)
tail = e.long(18.75, 12)
l.points.extend([(T(18.6875), 0, 8, True), (T(18.6875) + 16, 8, 8, False)])
l.points.extend(tail.points)
l.air = tail.air
e.c.longs.remove(tail)

# 19.875: two arcs leave the critical tap. Their final traces run
# inwards just six ticks after release, so carry the fingertips inwards
# along the guides. Neither release needs a separate outward rub.
e.cut(19.875, 8)
for l in heads(19.875):
    l.ex = True
    g, = [g for g in source.longs if g.kind == 'GUIDE' and g.tick == l.last]
    l.points.append(path(g)[-1])
    assert e.clear(g.tick/384, (g.last + 1)/384, ('FLK',)) == 2

# 20.625-21: two short guides among the alternating taps. Move
# through the middle of each without rubbing into the next strike.
# The last left trace lifts together with the real right-hand tap.
for m, x, mid, tip in ((20.625, 7, 9, 12), (20.875, 5, 3, 0)):
    e.cut(m, x)
    e.cut(m + 1/16, mid)
    e.cut(m + 1/8, tip)
    e.glide(4, (m, x), (m + 1/16, mid), (m + 1/8, tip), air='AIR' if tip == 0 else '')
# The right fingertip can catch this pickup while leaving the strip.
e.kind(20.8125, 10, 'CHR')
# 22.125: the short swipe moves to the right. The next three long
# sweeps start on the rightmost tap while the other hand lifts from
# the middle at 22.5 and 22.75, a quarter second apart.
for i, x in ((1, 4), (2, 7)):
    e.note(22.125 + i/24, x).flick = 'R'
for m in (22.25, 22.5, 22.75):
    l, = heads(m)
    l.ex = True
    if m > 22.25:
        e.cut(m, 14)
        l.points[0] = (T(m), 13, 3, True)
        e.add('CHR', m, 4, 8, air='AIR')

# 24.875: the same critical tap sends two arcs outwards. The left
# release continues across the field on the trace path. Keep the real
# left tap at 25.5 beside the end of that sweep.
e.cut(24.875, 8)
for l in heads(24.875):
    l.ex = True
    if l.points[-1][1] == 0:
        l.points.extend(point(n, n.tick == T(25.5)) for n in taps(25.26, 25.51) if n.trace)
assert e.clear(25.25, 25.26) == 2
e.cut(25.5, 14)
e.long(26.25, 14, end=True).air = 'AUR'
e.long(27.375, 11, end=True).air = 'AUL'

# 28.5: each wide trace is caught by the finger on the short hold
# below it. Restore the six individual holds instead of six full rubs.
assert e.clear(28.5, 29) == 12
for n in taps(28.5, 29):
    if not n.trace:
        e.hold(n.tick/384, (n.tick + 16)/384, *span(n.cell, n.width), ex=True)
lift(29, 12)
# 29.625: the two moving strips overlap. Catch the left tap with
# another finger, preserving the original width of both strips.
e.place(29.625, 1, 0, 8)

# 30: take the separate left lift. All three gold taps send four
# traces left. The second sweep ends just before the real head at
# 30 + 11/24. Follow the third across the rising strip.
e.cut(30, 14)
l, = heads(30)
e.c.longs.remove(l)
e.long(30, 1, end=True).air = 'AUL'
e.drop(30.25, 12)
e.long(30 + 11/24, 2).ex = True
e.clear(30.5, 30.69)
for m in (30, 30.25, 30.5):
    run = [n for n in taps(m, m + 65/384) if n.crit and (n.tick > T(m) or not n.trace)]
    assert len(run) == 5
    for n in run:
        e.add('FLK' if n.trace else 'CHR', n.tick/384, *span(n.cell, n.width),
              flick='L' if n.trace else '')
# 31-34: the little broken strokes around the glitching slides are
# decoration. Draw each once without new heads. Keep the shaking
# panels on their critical taps and follow the two sweeps on the floor.
for g in source.longs:
    if T(31.25) <= g.tick < T(34.5) and not g.head and not g.end:
        if g.kind != 'GUIDE' and g.last - g.tick <= 24:
            e.c.crushes.extend(trail(g, color='YEL'))
for m, key in ((32, 14), (34, 1)):
    gold(m + .375, 8)
    e.cut(m + .625, key)
    e.cut(m + .9375, 15 - key)
    ground(taps(m + .625, m + .94))

# 35.25: the two-key critical traces lie halfway along the outward
# swipes, 42 ms after each hit. Keep the whole motion perceptible.
for n in e.c.notes:
    if T(35.25) < n.tick < T(35.75) and n.kind == 'TAP' and n.width == 2:
        n.kind, n.flick = 'FLK', 'L' if n.cell < 8 else 'R'

# 38.5 and 38.75: the last traces of the two steps lie on the gold
# head and the opposite release respectively. Neither needs a rub.
e.cut(38.5, 14)
e.cut(38.75, 1)

# 42.25-43: three successive left sweeps. Carry the first one on
# from the preceding slide. End the last with both up traces together.
e.clear(42.3, 43.01)
l = e.long(42.25, 14, end=True)
first = taps(42.3, 42.5) + [n for n in taps(42.5, 42.51) if not n.crit]
l.points.extend(point(n, n is first[-1]) for n in first)
ground([n for n in taps(42.5, 42.76) if n.crit])
ground([n for n in taps(42.75, 43.01) if not n.crit], air='AIR')
e.add('CHR', 43, 4, 8, air='AIR')

# 48.917: these quick up traces move across the field. Swipe left
# and lift as one. The three critical sweeps at 50 end in a left lift
# on the last one while the right-hand tap lifts separately.
assert e.clear(48.91, 49.01) == 3
ground(taps(48.91, 49.01), air='AIR')
for m in (50.25, 50.5, 50.75):
    e.long(m, 14).ex = True
e.long(51, 2, end=True).air = 'AIR'

# 51.25: all four interlaced ribbons share one critical strike. Keep
# each shake and lift once per pair at 52. The four guides flicker
# during the instantaneous scroll change, with nothing to hit.
e.cut(51.25, 8)
for l in heads(51.25):
    l.ex = True
    if l.points[-1][1] in (0, 11):
        l.air = 'AIR'
assert e.clear(52, 52.01, ('FLK',)) == 2
for g in source.longs:
    if g.kind == 'GUIDE' and g.tick == T(52):
        e.c.crushes.extend(trail(g))

# 52.875 and 56.875: split the full-width hit. One hand follows the
# original returning curve. The other stays up through the shrinking
# traces. Only the last two plates fit beyond the moving edge before
# the ninth stroke on the line's ACTION.
for m, x, key in ((52.875, 0, 1), (56.875, 8, 14)):
    e.drop(m + 2/24, key)
    e.place(m, 8, x, 8)
    l, = heads(m)
    l.ex = True
    l.points[:1] = [(T(m), 8 - x, 8, True), (T(m) + 2, 0, 16, False)]
    e.line(m, key, m + .375)
    pulses = taps(m + .01, m + .38)
    assert len(pulses) == 9 and all(n.flick == 'U' for n in pulses)
    for n, w in zip(pulses[-3:-1], (2, 4)):
        e.plates((n.tick/384, 0 if x == 0 else 16-w, w, 5))
    e.c.lines[-1].points[-1] = (*point(pulses[-1])[:3], 5.0, True)

# 54: both rightward guides start on critical taps, meeting the new
# hit of the other hand. Preserve the independent tap at 54.5.
e.clear(54, 54.5)
e.cut(54.5, 14)
for m in (54, 54.25):
    ns = [n for n in taps(m, m + .26) if n.trace == (n.tick > T(m))]
    ground(ns)

# 59: keep the broad back-and-forth rubs leading here. The next three
# trace flicks lift in turn, first on the left and then on the ends of
# the crossing paths. The critical trace at 59.75 is the release.
lift(59, 1)
e.long(59, 10).ex = True
e.long(59.25, 11, end=True).air = 'AUR'
e.long(59.5, 1, end=True).air = 'AUL'
e.cut(59.75, 4)

# 60.375: the full-width tap starts the zigzag. The fingers travel
# through the moving flicks, lifting on the last at the right edge.
gold(60.375, 1)
l = e.long(60.375, 1)
l.points[0] = (l.tick, 0, 16, True)
l.air = 'AIR'

# 62.75: the left hand goes out and back under the right lift.
# The right tap at 63 then sweeps left over both of its traces.
e.cut(62.75, 1)
assert e.clear(62.8, 63.01, ('FLK',)) == 4
ground([n for n in taps(62.75, 63.01) if n.trace or not n.crit and not n.flick], False, 'AUL')
gold(63.75, 14)

# 70 and 71.5: both arcs start on the gold tap. Widen the short
# one along its outward trace flicks and lift at the last, leaving
# room for the next curved head. The slowed scroll precludes plates.
for m in (70, 71.5):
    e.cut(m, 8)
    for l in heads(m):
        l.ex = True
    l, = [l for l in heads(m) if l.last == T(m + .25)]
    assert e.clear(m + .25, m + .38, ('FLK',)) == 4
    l.points.extend(point(n, True) for n in taps(m + .26, m + .38))
    l.air = 'AIR'

# 70.875 and 71.078: carry each tap through its jumping strip to
# the matching critical trace. Preserve the instantaneous widening.
gold(70.875, 14)
e.cut(71, 12)
e.cut(71 + 5/64, 1)
e.cut(71 + 3/16, 5)
g, = [g for g in source.longs if g.tick == T(71 + 5/64)]
l = e.long(71.125, 10)
l.points[:0] = path(g)[:-1]
l.ex = True
# 71.25: four tiny flashes swell out of their taps. Draw the edges
# so the player sees the pulse without extra starts or releases.
for g in source.longs:
    if T(71.25) <= g.tick < T(71.375):
        e.c.crushes.extend(trail(g))
gold(72 + 61/64, 8)

# 74, 84.125, 86.25, 88.125 and 110.875: the up trace overlays
# two outward lifts. Both hands are already going up. At 75.25 a
# different hand takes the full-width flick after the sliding hand.
for m in (74, 84.125, 86.25, 88.125, 110.875):
    assert e.clear(m, m + .01, ('FLK',)) == 1
# 73.75: after the centre lift the middle chord stays down, leaving
# two eighths before the final double lift at 74.
e.air(73.75, 8)
e.long(75.25, 8, end=True).air = 'AIR'

# 82.25: the unjudged arc trails the right flick into the first hit.
# Draw it without a head under the lifting hand. At 83 protect the
# broad head from the outward swipe just before it.
e.drop(82.25, 8)
g, = [g for g in source.longs if g.tick == T(82.25)]
for side in (0, 1):
    e.draw(*((t/384, x + .5 + side*(w - 1)) for t, x, w, _ in path(g)), color='YEL')
e.long(83, 8).ex = True

# 92.25: both critical strokes turn back inwards, starting in gold.
for m in (92.25, 92.5):
    heads(m)[0].ex = True

# 93.25, 99.75 and 108.25: as at 28.5, the trace at each short
# hold's end catches the same finger. Keep each length and head.
for a, b, count in ((93.25, 94.125, 12), (99.75, 100.25, 6), (108.25, 108.75, 6)):
    pieces = [g for g in source.longs if T(a) <= g.tick < T(b) and g.kind == 'HLD']
    assert len(pieces) == count
    e.clear(a, b)
    for g in pieces:
        e.hold(g.tick/384, g.last/384, *span(*g.points[0][1:3]), ex=True)

# 95.75-96.125: three separate quick leftward sweeps before the
# wide up flick. Each runs through three flicks with no new head.
# The last stops short of the wide chord so it keeps its new strike.
e.clear(95.75, 96)
e.drop(96, 12)
for m in (95.75, 95.875, 96):
    for n in taps(m, m + .125):
        e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='L')

# 94.125 and 96.125: split the wide strike between the contracting
# ground strip and a hand that keeps flicking up. The airborne traces
# change width and sweep back across the field. Only cut the parts
# exposed as the ground strip retreats. Keep all nine bends.
for m, x in ((94.125, 8), (96.125, 0)):
    l, = [l for l in heads(m) if l.air]
    e.c.longs = [h for h in e.c.longs if h.tick != T(m) or h is l]
    l.ex = True
    l.points[:1] = [(T(m), 8 - x, 8, True), (T(m) + 2, 0, 16, False)]
    e.add('CHR', m, x, 8)
    pulses = [n for n in taps(m, m + .38) if n.trace and n.tick > T(m)]
    assert len(pulses) == 9 and all(n.flick == 'U' for n in pulses)
    via = [(n.tick/384, *span(n.cell, n.width), 5) for n in pulses[:-1]]
    exposed = [(6, 3), (5, 7)] if m == 94.125 else [(8, 3), (7, 5), (4, 8)]
    for n, (cell, width) in zip(pulses[-1-len(exposed):-1], exposed):
        e.plates((n.tick/384, cell, width, 5))
    e.line(m, x, m + .375, via=via)
    e.c.lines[-1].points[-1] = (*point(pulses[-1])[:3], 5.0, True)

# 94.75, 95, 96.75 and 97: the tap gives each four-trace run
# its start. Carry the lift to the end, one leftward sweep per beat.
for m in (94.75, 95, 96.75, 97):
    gold(m, 12)
    e.long(m, 12).air = 'AIR'

# 98.25: the taps are the two arc heads. Each ends on its own trace.
gold(98.25, 1)
gold(98.25, 12)
e.cut(98.375, 9)
e.cut(98.375, 14)

# 100.25-101: one broad critical strike at each beat. Preserve the
# full span of every hit. Lift on the right to start the 83 ms roll,
# then alternate hands on the floor up to the final left accent.
for n in taps(100.25, 101.01):
    if n.trace:
        m = n.tick/384
        assert e.clear(m, m + .01) == 2
        up = n.tick in {T(100.25), T(101)}
        e.add('CHR', m, 0, 16, air='AIR' if up else '')

# 102.125: nineteen up traces cover one headless expansion. Carry
# it in the air from the same central tap. The next ground note is
# well after the action at 102.75. Keep the two fans beyond it.
e.drop(102.125, 8)
e.clear(102.13, 102.75, ('FLK',))
e.line(102.125, 8, 102.75)
e.c.lines[-1].points[-1] = (T(102.75), 0, 16, 5.0, True)
pulses = taps(102.13, 102.75)
assert len(pulses) == 19 and all(n.trace and n.flick == 'U' for n in pulses)
for n in pulses:
    e.plates((n.tick/384, *span(n.cell, n.width), 5))

# 105.75-106.25: each trace widens over the preceding hit on the
# same edge. Keep the six separate short presses and their growth.
for i in range(6):
    m = 105.75 + i/12
    assert e.clear(m, m + 1/12) == 2
    ground(taps(m, m + 1/12), ex=False)

# 106.875-107.5: swipe the three separate rows of traces to the
# left, lifting on the very last one. At 110 the path changes
# direction four times in one continuous zigzag. Keep its final lift.
for m in (106.875, 107.125, 107.375):
    l, = heads(m)
    e.swipe(m, l.points[0][1], 'L')
e.air(107.5, 1)
l, = heads(110)
l.ex, l.air = True, 'AIR'

# 107.75 and 108: the first return stops when the other hand starts
# from the left. Keep both arcs and avoid extending the second across
# the first short hold at 108.25.
e.drop(107.75, 11)
e.cut(108, 1)
first = [n for n in taps(107.75, 108.01) if n.crit]
second = [n for n in taps(108, 108.26) if n.trace and not n.crit]
ground(first)
e.slide((108, 0, 7), *((n.tick/384, *span(n.cell, n.width), n is second[-1]) for n in second))

# 109.25: the two short return arcs overlap by one step. Follow
# each hand separately, with both taps as distinct gold heads.
e.drop(109.25, 14)
e.cut(109.375, 2)
e.cut(109 + 10/24, 14)
ns = taps(109.25, 109.55)
ground([n for n in ns if n.tick < T(109.375) or n.cell >= 9])
ground([n for n in ns if n.tick >= T(109.375) and n.cell < 7])
e.long(109.625, 11).ex = True

# 58: four guided strokes each start with their own attack. Keep
# the gold pickups and both short plain heads. A single held move
# per stroke leaves the other hand free to start the next one.
for i, (x, mid, tip) in enumerate(((7, 9, 12), (7, 4, 1), (11, 8, 5), (0, 3, 5))):
    m = 58 + i/8
    e.cut(m, x)
    e.cut(m + 1/24, mid)
    e.cut(m + 1/12, tip)
    e.glide(4, (m, x), (m + 1/24, mid), (m + 1/12, tip), ex=i % 2 == 0)

# 49-50 and 57.5-58: the short swipes travel left even when
# starting on the right. At 63 the first trace follows the
# second hand leftward. The narrow critical steps
# between the inward swipes at 68, 92 and 109 take their direction.
def swipe(m, end, way):
    for n in e.c.notes:
        if T(m) <= n.tick < T(end) and n.kind in ('TAP', 'FLK'):
            if any(s.tick == n.tick and s.trace for s in source.notes):
                n.kind, n.flick = 'FLK', way


swipe(49.5, 50.25, 'L')
swipe(57.5, 58, 'L')
swipe(63, 63.04, 'L')
for i in range(8):
    swipe(68.25 + i/8, 68.25 + (i + 1)/8, 'RL'[i % 2])
swipe(92.75, 93.09, 'L')
for i in range(3):
    swipe(108.875 + i/8, 108.875 + (i + 1)/8, 'RL'[i % 2])

# 11, 12 and 18: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((11.875, 1, 5), (11.875, 8, 8), (12.5, 1, 0), (12.5, 8, 8), (18.25, 0, 1),
                (18.25, 8, 8)):
    e.line(m, x, m+0.25, y)
# 26: carry the right flick straight up to the next slide.
e.line(26.625, 9, 26.875, 9)
# 84: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(84.125, 0, 8, 84.5, 0)

# 66.5-67.75: take each wide pair with opposite hands. Alternate the
# starting side on successive pairs, leaving the middle hits down.
for m, x, way in ((66.5, 0, 'AUR'), (66.875, 0, 'AUL'), (67.25, 0, 'AUR'), (67.625, 0, 'AUL')):
    e.air(m, x, way)

# 47.25: each gold hit opens through two traces in ten ms. One
# outward swipe per hand, followed by the original empty beat.
for x, way in ((0, 'L'), (12, 'R')): e.add('FLK', 47.25 + 1/96, x, 4, flick=way)

# 55.5: all four guides start on critical taps. Keep all
# four heads gold, including the two rightward sweeps.
for x, m in ((4, 55.5), (7, 55.75)): e.long(m, x).ex = True
# 92-93: each left brush still passes through the right
# tap after the left downbeat. Keep both right repeats.
for m in (92 + 11/12, 93 + 1/6): e.kind(m, 8, 'CHR')
save(e, 783, 35)
