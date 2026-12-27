"""怪獣になりたい MASTER"""
from song import *
from draft import path, span, trail
e = start()
source = load_pjsk(sys.argv[1])
T = e.t


def guides(m):
    return [l for l in source.longs if l.tick == T(m) and l.kind == 'GUIDE']


def gold(m, x):
    """The critical tap supplies the missing head, with its own full span."""
    n = e.note(m, x, ('CHR',))
    l = e.long(m, x)
    e.c.notes.remove(n)
    l.ex = True
    t, a, w, _ = l.points[0]
    if n.width > w:
        l.kind = 'SLD'
        l.points[:1] = [(t, n.cell, n.width, True), (t + 6, a, w, False)]


def outline(g):
    """Keep both edges continuous, including when the neck is narrow."""
    for side in (0, 1):
        e.draw(*((t/384, x + .5 + side*(w - 1)) for t, x, w, _ in path(g)), color='YEL')


def flick(m, key, way):
    n = e.note(m, key)
    n.kind, n.flick = 'FLK', way


def lift(m, key):
    n = e.note(m, key, ('FLK',))
    n.kind, n.flick, n.air = 'CHR', '', 'AIR'

# 2-9: the wide taps sit over the contracting and opening strips.
# 6, 8, 10-11 and 99-102: restore the fans of crossing threads. At 49
# a gold arc mirrors the slide. The two guides vibrating at 55
# are part of the scroll jump. Draw all of these without judgments.
fans = (6, 8, 10, 11, 55, 99, 100, 101, 102)
e.c.crushes = [q for q in e.c.crushes if q.tick//384 not in fans]
for g in source.longs:
    if g.kind == 'GUIDE' and g.tick//384 in fans:
        e.c.crushes.extend(trail(g))
outline(guides(49)[0])

# 10-11: swipe left along the held arc. At 11 the right hand lifts
# off its end, the other takes the rightward tap as the next gold head.
gold(11, 4)

# 14-20: the wide critical taps start the short headless holds.
# Contract to their actual lanes at once, leaving each new hit intact.
for m, key in ((14, 13), (14.375, 1), (15, 1), (15.375, 13), (16.375, 2),
               (18, 2), (18.375, 10), (19, 13), (19.625, 1), (20.375, 8)):
    gold(m, key)

# 14.75-19.75: the plain part of the trace is on the release, the full
# up trace belongs to the adjacent tap. At 20.75 it is the broad end.
for m, end, key in ((14.75, 2, 9), (15.75, 11, 3), (18.75, 10, 3), (19.75, 2, 9)):
    e.cut(m, end)
    e.air(m, key)
e.cut(20.75, 8)
e.long(20.75, 2, end=True).air = 'AIR'
# 19.375 and 19.5: the two guides sweep inwards from opposite edges.
for i, x, way in ((1, 4, 'R'), (2, 6, 'R'), (4, 10, 'L'), (5, 8, 'L')):
    flick(19.375 + i/24, x, way)

# 22: one half of the full-width tap lifts, the other starts the long
# pulse. At 23 and 24 use the free hand for the two outside up traces.
e.place(22, 8, 0, 8)
l = e.long(22, 12)
l.ex = True
l.points[:1] = [(T(22), 8, 8, True), (T(22) + 4, 0, 16, False)]
lift(23, 2)
lift(24, 13)

# 25 and 42-49: each little hold or turn over the moving background
# is played in the original. Keep the full width of the lower strip.
# 26.5-39.5, 41 and 64: each headless long starts at a critical tap.
for m in [i + .5 for i in range(26, 38)] + [38, 38.5, 39, 39.5, 41, 64, 64.25]:
    for l in [l for l in e.c.longs if l.tick == T(m)]:
        gold(m, l.points[0][1])

# 53.5: stay down on the shrinking staircase. Let the right finger
# land beside the first left hold at 54. At 97.625 the other guide
# doubles back twice while the right hand strikes the independent taps.
assert [l.points[0][0] for l in e.c.lines] == [T(53.5), T(97.625)]
e.c.lines.clear()
e.cut(53.5, 14)
e.cut(54, 9)
# Let the change from eighths to twelfths set the pace. A one-key
# notch at the first triplet would interrupt the narrow strip.
e.glide(2, (53.5, 14), (53.625, 13), (53.75, 11),
        (54 - 1/6, 10), (54 - 1/12, 9), (54, 8))
e.cut(97.625, 7)
e.cut(97.875, 1)
e.drop(97.75, 4)
e.slide((97.625, 5, 6), (97 + 16/24, 3, 4, False), (97 + 17/24, 0, 3, False),
        (97.75, 3, 2, False), (97 + 19/24, 5, 3, False),
        (97 + 20/24, 3, 2, False), (97.875, 0, 3))

# 54.969: this is the last outward swipe before the scroll jump.
flick(54.96875, 11, 'R')
# 57, 59: both hands already lift from the chord. At 58.5 and 60.5
# the up trace is the release of the widening, shaking slide.
for m in (57, 59):
    e.cut(m, 8)
    e.cut(m + 1.5, 8)
    e.long(m + 1, 8).air = 'AIR'

# 57.75 and 59.75: three guides, three strikes, alternating inwards.
# A single zigzag jumps between different hands. Stop the last sweep
# six ticks short to leave the next same-key slide its own head.
for m, key in ((57.75, 13), (59.75, 1)):
    e.drop(m, key)
    assert e.clear(m, m + .25) == 2
    for i in range(3):
        g, = guides(m + i/12)
        points = path(g)
        if i == 2:
            t, x, w, _ = points[-1]
            points[-1] = (t - 6, x, w, True)
        e.c.longs.append(Long('SLD', points, ex=True))
    e.long(m + .25, 8).ex = True

# 61-62: each outward swipe reaches a headless strip. Give it a gold
# head to catch the incoming hand. The first FLK already sets direction.
for m, key in ((61.4375, 14), (62.4375, 1)):
    e.cut(m, key)
    e.long(m, key).ex = True

# 65-68: on the full-width starts one side flicks up. Let the hand
# already on the narrow strip take the rest of the head and hold both.
# The next two outer traces are one motion, 17 and 34 ms after release.
for m, key, x, w in ((65, 2, 11, 5), (66, 13, 0, 5),
                     (67, 2, 11, 5), (68, 13, 0, 5)):
    lift(m + .375, key)
    l = e.long(m + .375, x)
    l.ex = True
    l.points[:1] = [(l.tick, x, w, True), (l.tick + 4, 0, 16, False)]
    assert e.clear(m + .76, m + .8, ('FLK',)) == 2

# 67.375, 68.375: the return arcs are headless continuations of the
# strips just held. Restore the full bends in place of black outlines.
# The centre up trace at their ends supplies the lift.
e.c.crushes = [q for q in e.c.crushes if q.tick//384 not in (67, 68)]
for m, key in ((67, 13), (68, 1)):
    g, = [l for l in source.longs if l.tick == T(m + .375) and not l.head]
    l = e.long(m + .375, key, end=True)
    l.points.extend(path(g)[1:])
    l.air = 'AIR'
    e.cut(m + .75, 8)
    # 67.75 and 68.75: lift in the middle. Take the new gold
    # attack where it contracts next, clear of that release.
    # The other strip is still wide enough to cover with this hand.
    e.handoff(m + .75, 0 if m == 67 else 11, 5)

# 69: the releases and the five pairs all flick apart, 182 ms per pair.
# Lift on the releases, the second pair and the last. Strike all the others.
for key, way in ((1, 'AUL'), (13, 'AUR')):
    e.long(69, key, end=True).air = way
for m, key in ((69 + 1/2, 7), (69 + 1/2, 14), (69 + 2/3, 1), (69 + 2/3, 6)):
    e.air(m, key, '')
e.air(69 + 1/3, 8, 'AUR')

# 71: the left outline is unjudged. Draw it so that hand can lift
# while the right follows the mirror curve to its up flick.
g, = [l for l in source.longs if l.tick == T(71) and not l.end]
outline(g)
left, right = sorted((l for l in e.c.longs if l.tick == T(71)), key=lambda l: l.points[1][1])
e.c.longs.remove(left)
e.place(71, 8, 0, 8)
right.points[:1] = [(T(71), 8, 8, True), (T(71) + 2, 0, 16, False)]
right.ex, right.air = True, 'AIR'

# 73: each trace is still under the finger that hit the edge 34 ms
# earlier. Use one short gold hold per hit, growing with the
# attacks themselves. Widening each tip to the full trace would
# join the two hands and lose nine of the sixteen strikes.
e.drop(73 + 13/32, 8)
e.clear(73, 74)
for i in range(16):
    t = T(73 + i/16)
    a, b = sorted((n for n in source.notes if t <= n.tick < t + 24), key=lambda n: n.tick)
    assert not a.trace and b.trace
    e.hold(t/384, b.tick/384, *span(a.cell, a.width), ex=True)

# 74.375: the left quarter lifts and the rest contracts to the right.
# 74.75: lift from that corner as the left takes over. Follow every
# trace, including repeated widths, up to the next full-width strike.
# The left edge never moves. Stay down as the strip contracts,
# then strike the right half at 75 with the returning hand.
e.clear(74.375, 75)
e.drop(74.9375, 1)
e.add('CHR', 74.375, 0, 4, air='AIR')
for m, x, until in ((74.375, 4, 74.75), (74.75, 0, 75)):
    points = [(m, x, 12)]
    for n in source.notes:
        if T(m) < n.tick < T(until) and n.trace:
            points.append((n.tick/384, *span(n.cell, n.width), False))
    if x:
        points.append((74.75, 12, 4))
    else:
        points[-1] = (*points[-1][:3], True)
    e.slide(*points, ex=True, air='AIR' if x else '')

# 75 and 83: retain both shaking paths. At 75 continue the left
# sweep under the right attack. At 83 keep both halves of the chord.
e.cut(75, 8)
for l in e.c.longs:
    if l.tick == T(75):
        l.ex = True
        x = 8 if l.last == T(76) else 0
        l.points[:1] = [(l.tick, x, 8, True), (l.tick + 2, 0, 16, False)]
    if l.tick == T(83):
        x = 0 if l.last == T(84) else 8
        e.cut(83, x)
        l.points[0] = (T(83), x, 8, True)
        l.ex = x == 0
# 76 and 84: keep the narrow strip down. The real gold tap to
# its side is clear of the strip, so lift with that hand.
for m, x in ((76, 2), (84, 11)):
    e.long(m, 7, end=True).air = ''
    e.note(m, x).air = 'AIR'

# 78: a short outward swipe shares the next slide's keys. The other
# flicks at 80.375 all run left. At 80.875, 87.3125 and 88.3125 the
# narrow intermediate traces are part of the swipe, 34 ms from its tap.
e.long(78, 8).ex = True
for i, key in enumerate((12, 10, 9), 1):
    flick(80.375 + i/32, key, 'L')
for m, x, way in ((80.90625, 4, 'L'), (80.96875, 12, 'R'),
                  (87.34375, 12, 'R'), (88.34375, 4, 'L')):
    flick(m, x, way)

# 82: a gold flash inside the scroll jump has neither judged end.
# Keep the full-width strike and draw the contracting edges.
e.drop(82, 8)
g, = [l for l in source.longs if l.tick == T(82)]
outline(g)

# 85: seven little strokes run from a critical tap to its own trace
# in 37-40 ms. Keep the alternating starts and catch each trace on
# its slide instead of asking the same hand to strike again.
assert e.clear(85, 85.5) == 14
for g in source.longs:
    if T(85) <= g.tick < T(85.5):
        a, = [n for n in source.notes if not n.trace and abs(n.tick - g.tick) <= 1]
        b, = [n for n in source.notes if n.trace and abs(n.tick - g.last) <= 1]
        e.slide((a.tick/384, *span(a.cell, a.width)), (b.tick/384, *span(b.cell, b.width)), ex=True)

# 85.5: five full-width flicks 109 ms apart. Lift right, left, tap,
# right, left. Plates would hide the pair starting immediately at 86.
for i in (0, 1, 3):
    e.air(85.5 + i/10, 8)

# 89.875: two guides cross in 136 ms and flick out. Follow the X
# instead of striking pairs of tiny repeated holds inside the sweep.
e.clear(89.875, 90.01)
for l in list(e.c.longs):
    if T(89.875) < l.tick < T(90):
        e.c.longs.remove(l)
for g in guides(89.875):
    e.c.longs.append(Long('SLD', path(g), ex=g.ex, air='AUR' if g.ex else 'AUL'))

# 91 and 93: a single pressed finger steps to the next lane under
# the bridging traces. Both links are headless. Preserve the two
# extra relay points at 93 and all taps played with the other hand.
for m in (91, 93):
    l = e.long(m + 1/6, 9)
    l.kind = 'SLD'
    for i, key in ((2, 12), (3, 14)):
        link = e.long(m + i/6, key)
        l.points[-1] = (link.tick - 2, *l.points[-1][1:3], False)
        l.points.extend(link.points)
        e.c.longs.remove(link)

# 99-102: start each layer with its critical tap. Four fingers can
# spread out from the centre to lift in pairs at 103.
for m in range(99, 103):
    gold(m, 8)

# 105: the directional traces 11 ms after the two side flicks are
# the same outward movement. The two AIRs already carry it.
assert e.clear(105, 105.02, ('FLK',)) == 2

# 108: the two right flicks carry the ending hand up while the other
# starts the returning curve. At 108.25 restore the two independent
# V-shaped guides, mirrored from 107.25, with a separate strike each.
e.cut(108, 3)
# 107.875: flick in and back out. The final swipe lifts clear
# of the incoming left curve, on the three keys at the right.
e.swipe(107.875, 12, 'LLLLRRRR', head='CHR')
e.place(108, 14, 13, 3)
e.air(108, 14, 'AUR')
e.drop(108.25, 12)
e.cut(108 + 137/384, 2)
e.cut(108 + 151/384, 12)
for g in source.longs:
    if T(108.25) <= g.tick < T(108.5) and g.kind == 'GUIDE':
        points = [(t, *span(x, w), i == 0 or i == len(g.points) - 1)
                  for i, (t, x, w, _) in enumerate(g.points)]
        e.c.longs.append(Long('SLD', points, ex=g.ex))

# 82: carry the paired flicks over the gap to the two new heads.
e.line(82.75, 0, 83, 0)
e.line(82.75, 8, 83, 8)

# 16.5 and 20.5: the full hit contracts to a short strip.
# Change hands on each new attack, right then left. At 20.625
# the right still holds its quarter as the left takes the last up.
e.handoff(16.5, 5, 10)
e.handoff(16.625, 1, 10)
e.handoff(20.5, 11, 4)
save(e, 671, 35)
