"""トレジャーガーデン MASTER"""
from song import *
from draft import path, span
e = start()
source = load_pjsk(sys.argv[1])

# 3, 47, 69, 74-75, 79, 81, 84 and 103: the unjudged strokes on
# the holds spell a count, hearts, notes, START, crosses, question
# marks and a sight. Trace the whole figures once. Keep their single
# underlying presses and all the taps beside them.
e.c.crushes = [z for z in e.c.crushes if z.tick // 384 not in (47, 69, 84, 103)]


def ink(m, height, x, width, *strokes):
    for stroke in strokes:
        e.draw(*((m + height*y, x + width*u) for u, y in stroke), color='BLK')

# 3: one to four from the bottom up, on successive quarters. The
# crossbars lean slightly so they are visible on a moving field.
ink(3.025, .125, 6, 4, [(.14, .68), (.5, 1), (.5, 0)])
ink(3.25, .132, 5.4, 5.2, [(0, .72), (.12, .94), (.45, 1), (.84, .93), (1, .72),
                              (.88, .55), (0, .04), (1, .13)])
ink(3.5, .14, 5.4, 5.2, [(0, .82), (.25, .98), (.72, .94), (.96, .78), (.82, .6),
                           (.36, .5), (.82, .4), (1, .22), (.73, .05), (.3, 0), (0, .15)])
ink(3.742, .148, 5, 6, [(.68, 0), (.68, 1), (0, .34), (1, .22)])

# 47 and 103: hearts on the left, a quaver then a beamed pair on
# the right. The upper lobes and note heads are easy to lose where
# the decorative slides meet a hold's change of colour.
for m in (47, 103):
    ink(m + .034, .155, .7, 7.7,
        [(.5, 0), (.17, .4), (.01, .68), (.05, .9), (.23, 1), (.4, .93),
         (.5, .77), (.6, .93), (.77, 1), (.95, .9), (.99, .68), (.83, .4), (.5, 0)])
for m, x in ((47.79, 10), (103.79, 8.8), (103.79, 14.1)):
    ink(m, .16, x, 1, arc(0, .16, 1.16, .146, 0, 2, 12), [(1.16, .16), (1.16, .98)])
ink(47.79, .16, 11.16, 3.2, [(0, .98), (.7, .8), (1, .6), (.85, .46)])
ink(103.79, .16, 9.96, 5.3, [(0, .98), (1, .9)])

# 69.625: five small letters between the edges of the full hold.
letters = [
    [[(.96, .85), (.72, 1), (.21, .96), (.03, .77), (.21, .57),
      (.78, .43), (.98, .24), (.81, .06), (.28, 0), (0, .14)]],
    [[(0, 1), (1, .92)], [(.5, .96), (.5, 0)]],
    [[(0, 0), (.5, 1), (1, 0)], [(.22, .39), (.78, .34)]],
    [[(0, 0), (0, 1), (.7, .94), (.98, .8), (.9, .59), (.57, .51), (0, .47)],
     [(.47, .51), (1, 0)]],
]
for i, strokes in enumerate(letters + [letters[1]]):
    ink(69.616, .145, .55 + i*3.12, 2.46, *strokes)

# 74.75-75.375: five short crossed marks, one on each held key.
for m, x in ((74.71875, 5.8), (74.90625, 11.6), (75.03125, 3.6),
             (75.15625, 8.6), (75.28125, .6)):
    ink(m, .083 if x == 5.8 else .0625, x, 3.8, [(0, 0), (1, 1)], [(1, 0), (0, 1)])
for m, x in ((79.5, 9.1), (81.5, 2.1)):
    ink(m + .042, .157, x, 4.5, [(0, .76), (.11, .94), (.39, 1), (.77, .96),
                                   (1, .79), (.92, .62), (.5, .39), (.5, .28)],
        arc(.5, .07, .093, .066, 0, 2, 8))
# 84.5: the sight consists of two nested rings and two crosshairs.
ink(84.53, .253, 8, 1, arc(0, .5, 6, .39, 0, 2, 28), arc(0, .5, 3.4, .23, 0, 2, 22),
    [(-7.45, .42), (7.45, .58)], [(0, 0), (0, 1)])
# 87.995: two unjudged flashes in the scroll jump, mirrored on
# either side. The speed change supplies the duration on screen.
for l in source.longs:
    if l.tick == e.t(88) - 2:
        for side in (0, 1):
            e.draw(*((t/384, x + .5 + side*(w - 1)) for t, x, w, _ in l.points), color='YEL')

# 2, 52, 60, 92, 100 and 116: both pickups have their own guides.
# Follow each sweep even when its first half is still on the near side.
for g in source.longs:
    if g.kind != 'GUIDE' or g.tick // 384 not in (2, 52, 60, 92, 100, 116): continue
    way = 'R' if g.points[0][1] < g.points[-1][1] else 'L'
    for n in e.c.notes:
        if n.kind == 'FLK' and g.tick < n.tick <= g.last: n.flick = way

# 4, 16, 38 and 46: lift on the left from the broad accent or
# release. The right can then take its own lift 224 ms later.
for m in (4, 46): e.long(m, 7, end=True).air = 'AIR'
for m in (16, 38): e.air(m, 7)
# 7.5: the tap and up trace occupy the same keys. Pass the shaking
# strip to the left across the joint, allowing the right to lift on
# that tap and again at 8. Leave 7.75 grounded between them.
e.clear(7.5, 7.51)
e.add('CHR', 7.5, 4, 8, air='AIR')
# 14.75-15.25: right, left on the centre, right on the centre.
# 26-35: the wide arrow and the next one are on opposite hands.
for m, k, air in ((14.75, 12, 'AIR'), (15, 7, 'AIR'), (26, 4, 'AUL'),
                  (30.75, 12, 'AUR'), (32, 4, 'AUL'), (34.75, 4, 'AUL')):
    e.air(m, k, air)

# 29.75: a fresh tap starts the second guide beside the last
# trace of the first. Keep two separate sweeping hands.
e.drop(29.5, 14)
e.cut(29.75, 6)
for m in (29.5, 29.75):
    head = next(n for n in source.notes if n.tick == e.t(m) and not n.trace)
    run = [n for n in source.notes if n.trace and head.tick < n.tick <= e.t(m + .25)]
    e.slide((m, *span(head.cell, head.width)),
            *((n.tick / 384, *span(n.cell, n.width), n is run[-1]) for n in run))
# 62 and 63: a full tap starts the narrowing strip on one side.
# Keep the other half for the side lift and restore the full width.
for m, side in ((62, 0), (63, 8)):
    e.place(m, 8, side, 8)
    l = e.long(m, 8)
    l.points[:1] = [(e.t(m), 8 - side, 8, True), (e.t(m) + 2, 0, 16, False)]
    l.ex = True
# 74.625: one inward swipe arrives 14 ms before the first cross.
e.note(74.640625, 4).flick = 'R'
e.long(74.65625, 7).ex = True
# 77.5: the three moving gold taps over the shaking strip are real.
# 86: the full trace is already covered by the two outward flicks.
e.c.notes.remove(e.note(86, 8, ('FLK',)))
# 97: the two trace fans settle on the outside, the first lifting as
# the second begins. Ease out to the narrow edge trace before the last
# stationary step, clear of the next head. Keep every sixteenth.
def fan(m, right):
    for i in (*range(0, 61, 6), 72, 96):
        u = max(0, 1 - i/60)**2
        x, w = 5*u, 5 + u
        yield (m + i/384, 16 - x - w if right else x, w, i in (0, 96))

e.drop(97, 7)
e.slide(*fan(97, True), air='AIR')
e.cut(97.25, 7)
e.clear(97.25, 97.5, ('FLK',))
e.drop(97.4375, 1)
e.slide(*fan(97.25, False))

# 106, 114, 118, 119 and 137: each tap is the head of the curve
# underneath it. Its sideways motion needs contact throughout. Protect
# the gold starts and the one just reached by the brush at 136.97.
for m, k in ((106.25, 7), (114, 7), (118, 10), (119, 5), (137, 12)):
    e.cut(m, k)
    e.long(m, k).ex = m != 106.25
# 110.25: both strips release together. Keep both lifts and leave
# the right tap grounded one beat later.
e.long(110, 13).air = 'AUR'
e.air(110.5, 13, '')

# 112.75-113.5: each side is held from the first head to the last
# outward release. Rejoin all the pulses and the headless final hold
# before writing, preserving the width change at every join.
for x in (0, 8):
    parts = sorted((l for l in e.c.longs if e.t(112.75) <= l.tick < e.t(113.5)
                    and l.points[0][1] == x), key=lambda l: l.tick)
    first = parts[0]
    for l in parts[1:]:
        assert first.last == l.tick
        first.points.extend(l.points[1:])
        first.air = l.air
        e.c.longs.remove(l)

# 130: both sides flick outwards where the sweep reaches the right.
e.long(129.75, 2).air = 'AUR'
# 138-139: the free hand follows each slow arc all the way out.
# At 139.75 the centre tap begins the last, widening brush to the left.
for g in source.longs:
    if g.kind != 'GUIDE' or g.tick / 384 not in (138, 139, 139.75): continue
    e.cut(g.tick / 384, 8)
    e.clear(g.tick/384, g.last/384 + .002, ('FLK',))
    pts = path(g)
    pts[-1] = (*pts[-1][:3], True)
    e.c.longs.append(Long('SLD', pts, air='AUL' if g.tick == e.t(139.75) else ''))
# 141.5: the last sweep reaches the left edge 42 ms before the
# full-width lift. Protect that attack from the sliding hand.
e.kind(141.5, 7, 'CHR')

# 93.75 and 101.75: swipe from one gold hit into the next double
# head, reversing the gesture in the repeat. Keep the outside chord.
for m, x, way in ((93.75, 2, 'R'), (101.75, 13, 'L')):
    e.swipe(m, x, way, head='CHR')
    for key in (1, 12): e.long(m + .25, key).ex = True
# 136.75: two independent taps send three fast traces each towards
# the centre. Follow them without a release before either new tap.
e.drop(136.75, 13)
e.add('TAP', 136.75, 9, 7)
for n in source.notes:
    if n.trace and e.t(136.75) < n.tick < e.t(137):
        e.add('FLK', n.tick/384, *span(n.cell, n.width), flick='L' if n.tick < e.t(136.875) else 'R')

# 12 and 16: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((12.25, 0, 4), (16.25, 8, 8)):
    e.line(m, x, m+0.375, y)
# 13 and 17: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((13.25, 0, 4), (17.25, 8, 8)):
    e.line(m, x, m+0.375, y)
# 30 and 32: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((30.125, 3, 5), (32.125, 8, 8)):
    e.line(m, x, m+0.375, y)
# 76, 91 and 99: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((76.125, 0, 4), (91.25, 0, 3), (99.25, 11, 8)):
    e.line(m, x, m+0.375, y)

# 2.75: the last right flick lands 56 ms before the full-width
# repeats. Protect only their first attack.
e.kind(2.75, 0, 'CHR')
save(e, 686, 33)
