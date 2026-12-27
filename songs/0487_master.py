"""ダイジョブですか？ MASTER"""
from song import *
from draft import path, span, trail
e = start()
source = load_pjsk(sys.argv[1])
T = e.t


def traces(a, b):
    return [n for n in source.notes if n.trace and T(a) < n.tick <= T(b)]

# 12-16: each full-width strike leads a grounded sweep. Narrow to
# the guide at once, follow all the traces, then leave each turning
# point's opposite-hand strike alone. The taps at 83 and 85 make two
# smaller return journeys while the other hand holds the side strip.
assert len(e.c.lines) == 5
e.c.lines.clear()
for g in source.longs:
    if g.kind != 'GUIDE':
        continue
    a, b = g.tick/384, g.last/384
    if a not in (12, 13, 14, 14.5, 15, 15.5, 83.125, 85 + 1/3):
        continue
    p, q = path(g)[0], path(g)[-1]
    e.cut(a, 8)
    if a < 16:
        # m13-15.5: the full-width tap starts the other hand
        # at the far edge. Follow its guide immediately; stretching
        # the head across the old tip would erase this attack.
        first = [(g.tick, 0, 16, True), (g.tick + 4, p[1], p[2], False)] if a == 12 else [p]
        e.clear(a, b, ('FLK',))
    else:
        first = [p]
        e.cut(b, q[1])
    mid = [(n.tick, *span(n.cell, n.width), False) for n in traces(a, b) if n.tick < g.last]
    if a < 16:
        # 12-13: keep the two straight legs the same width. At 14-16
        # the hand slows just before each reversal. Mark the quarters
        # without cutting into alternating tile edges.
        mid = []
        for n in traces(a, b):
            if n.tick == g.last: continue
            distance = min(n.tick - g.tick, g.last - n.tick)
            if a < 14:
                x = 6 * distance / 96 if distance <= 96 else 6 + 5 * (distance - 96) / 96
            else:
                x = (0, 2.5, 5, 7.5, 9)[distance // 24]
            mid.append((n.tick, 16 - p[2] - x if p[1] else x, p[2], n.tick % 96 == 0))
    e.c.longs.append(Long('SLD', first + mid + [q], ex=True))

# 25: the rightward hits grow from the centre. Alternate hands,
# with 268 ms between lifts for each.
for i in range(4):
    e.air(25 + i/8, 8, 'AUR')

# 29: the left arc is unjudged. Draw its complete path from the
# flick. The right arc starts with the critical tap and lifts at 30.
g, = [l for l in source.longs if l.tick == T(29)]
e.drop(29, 2)
e.c.crushes.extend(trail(g))
e.cut(29.25, 13)
l = e.long(29.25, 13)
l.ex = True
l.points[:1] = [(T(29.25), 9, 7, True), (T(29.25) + 2, 11, 5, False)]

# 31: the widening chords frame taps 67 ms apart. Leave both hands
# down for the roll, keeping the final lift at 31.75.
for m in (31, 31.25, 31.5):
    e.air(m, 8, '')

# 50 and 70: retain each glitch through the speed changes. At 73
# the edge traces stay under the finger until its actual up flick.
l = e.long(73 + 1/16, 1)
assert e.clear(73.6, 73.8, ('FLK',)) == 2
l.points[-1] = (T(73.75), 0, 3, True)
l.air = 'AIR'

# 80: tap on the last narrow step, hold through the slowdown and
# release on the trace flick. There is no airborne action at 0.05x.
e.cut(80, 1)
e.cut(81, 1)
e.hold(80, 81, 0, 2, air='AIR')

# 93.375-98: the critical tap begins the right strip. It opens to
# full width. All 28 pieces after it are headless links at the scroll
# jumps. Keep their times as visible relays with no extra strikes.
e.cut(93.375, 13)
l = e.long(93.375, 13)
l.ex = True
links = sorted((h for h in e.c.longs if T(96) <= h.tick < T(98)), key=lambda h: h.tick)
assert len(links) == 28
for h in links:
    assert h.tick == l.last and h.points[0][1:3] == (0, 16)
    l.points.append(h.points[-1])
    e.c.longs.remove(h)

# 102: the guide closes on an up trace beside a new slide.
n = e.note(102, 1)
n.kind, n.air, n.flick = 'CHR', 'AIR', ''
# 105: lift left from the release, holding the plain traces with
# the right hand into the headless slide at 105.5. Hang the three
# repeated up flicks on the left line, ending it at the last flick.
assert e.clear(105, 105.51, ('FLK',)) == 9
e.line(105, 1, 105.5)
for m in (105.125, 105.25, 105.375):
    e.plates((m, 0, 7, 5))
l = e.long(105.5, 10)
l.points[:0] = [(T(105.0625), 8, 8, True), (T(105.5) - 2, 8, 8, False)]
l.ex = True

# 106-109: at 254 BPM the same-side flicks a beat apart would
# repeat after 236 ms. Lift on the actual releases and every other
# stroke. The right hand can lift at 107.75 before the left at 108.
e.long(106.25, 1, end=True).air = 'AUL'
e.air(106.75, 1, 'AUL')
e.air(107.25, 1, 'AUL')
e.long(107.25, 12, end=True).air = 'AUL'
e.long(108.25, 13, end=True).air = 'AUR'

# 109: the three traces leaving each release lead straight to the
# next hold. Follow their directions and guard both new heads.
for m, key, way in ((109.25, 12, 'R'), (109.5, 1, 'L')):
    e.long(m, key).ex = True
    for n in e.c.notes:
        if T(m - .125) < n.tick < T(m) and n.kind == 'FLK':
            n.flick = way

# 125: take the opening right flick before the last left-right pair.
e.air(125, 8, 'AUR')

# 127.5: the right hand lifts. The left rubs five widening flicks
# back and forth into the full-width head, one per original upward trace.
for i, way in enumerate('LRLRL', 1):
    e.note(127.5 + i/24, 7, ('FLK',)).flick = way
e.long(127.75, 8).ex = True

# 131.5-132: each 59 ms swipe carries all three traces to the right.
for n in e.c.notes:
    if T(131.5) < n.tick < T(132) and n.kind == 'FLK':
        n.flick = 'R'

# 136.1875: the last guide flickers sideways twice before shrinking
# in the scroll jump. Draw both edges with no extra playable tail.
g, = [g for g in source.longs if g.tick == T(136.1875) and g.kind == 'GUIDE']
for side in (0, 1):
    e.draw(*((t/384, x + .5 + side*(w - 1)) for t, x, w, _ in path(g)), color='YEL')

# 5: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x in ((5.5625, 8), (5.8125, 0)):
    e.line(m, x, m+0.1875, x)
# 32 and 43: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((32.25, 4, 0), (32.25, 8, 8), (43.875, 0, 1), (43.875, 8, 11)):
    e.line(m, x, m+0.25, y)
# 45 and 110: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((45.625, 0, 0), (45.625, 11, None), (110.25, 1, 4), (110.25, 8, None)):
    e.line(m, x, m+0.25, y)
# 53 and 113: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((53.75, 5, 0), (53.75, 8, 8), (113.75, 0, 1), (113.75, 8, 8)):
    e.line(m, x, m+0.25, y)
# 121: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(121, 8, 121.5, 8)

# 132: the rightward run leaves the left edge of the next
# broad slide only just clear. Keep the original gold attack.
e.long(132, 0).ex = True

# 36.625: repeat the right brush on the outward chord. At 115-117 the
# left stroke reaches the wall before each new downbeat. Keep the
# other hand on its own keys.
for m, x in ((36.625, 11), (115, 0), (116, 0), (117, 0)): e.kind(m, x, 'CHR')
save(e, 487, 34)
