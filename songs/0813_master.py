"""at MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])


def run(a, b, side=None, air=''):
    notes = [n for n in source.notes if e.t(a) <= n.tick <= e.t(b)
             and (side is None or (n.cell >= 8) == side)]
    e.slide(*((n.tick/384, *span(n.cell, n.width), n in (notes[0], notes[-1]))
              for n in notes), ex=True, air=air)


# m1-9. Restore the flares and all the pairs of rays, even where they
# run over the widening strip. The gold tap is the one head, its centre
# trace the release. Draw the narrow glitch inside it without a new hit.
e.c.crushes = [z for z in e.c.crushes if z.tick >= e.t(10)]
for g in source.longs:
    if g.kind == 'GUIDE' and g.tick < e.t(10):
        e.c.crushes.extend(trail(g))
for l in e.c.longs[:]:
    if l.tick == e.t(6):
        if l.points[-1][2] == 16:
            l.ex = True
        else:
            e.draw(*((t/384, x + w/2) for t, x, w, _ in l.points), color='BLK')
            e.c.longs.remove(l)
e.cut(6, 7)
e.cut(9, 7)
# The flares at 0.9375 and 2.8125 start with centre traces.
# At 3.90625 the two-key tip belongs to the rightward brush.
e.flick(.9375, 7, 'R')
e.flick(2.8125, 7, 'L')
e.flick(3.90625, 11, 'R')

# m18.75 and 62-68. These guides begin with taps or plain traces,
# never flicks. The first pair walks right together and lifts. Later
# the free hand traverses the wide slide twice in each phrase.
for line in e.c.lines[:]:
    a, x = line.points[0][:2]
    b, y = line.points[-1][:2]
    if a != e.t(24.5):
        e.cut(a/384, x)
        e.cut(b/384, y)
        if a == e.t(18.75):
            run(a/384, b/384, x >= 8, 'AIR')
        else:
            run(a/384, b/384)
    e.c.lines.remove(line)

# m24.5: stay down on the left edge of the centre trace.
# Four ticks later it meets the left rail. Only the right
# hand needs to join, on gold. Keep the two ups and draw the
# scattered flashes at their own ticks here and in m56.
e.cut(24.5, 7)
for k in (0, 11):
    e.drop(24.5 + 4/384, k)
    e.cut(25, k)
left = e.long(24, 7)
left.points.extend([(e.t(24.5)+4, 0, 5, True), (e.t(25), 0, 5, True)])
left.air = 'AIR'
e.hold(24.5+4/384, 25, 11, 5, ex=True, air='AIR')
for l in source.longs:
    if l.kind != 'GUIDE' and l.tick < l.last and (
            e.t(24.51) <= l.tick < e.t(25) or e.t(56.2) < l.tick < e.t(56.5)):
        e.c.crushes.extend(trail(l, color='BLK'))

# m29, 31 and 96-97. A gold tap with an up trace on the very same
# keys is one full-size accented lift. Leave the opposite taps intact.
for m in (29.25, 31.75, 96.75, 96.9375, 97.125, 97.375, 97.5625, 97.75):
    up = next(n for n in source.notes if n.tick == e.t(m) and n.flick == 'U')
    x, w = span(up.cell, up.width)
    e.cut(m, x)
    e.cut(m, x)
    e.add('CHR', m, x, w, air='AIR')

# m35.75. Both gold hits freeze in place, then flick out at the ends
# of the guides. m39-40. The wide critical markers are slide ends.
e.clear(35.75, 36.8)
for x, air in ((0, 'AUL'), (9, 'AUR')):
    e.hold(35.75, 36.75, x, 7, ex=True, air=air)
for m, k in ((39.875, 12), (40.0625, 2), (40.25, 12)):
    e.cut(m, k)

# m43-44 and 87-88. Each gold hit crosses the whole field in 46 ms.
# In the first pair lift at the exit. Later the opposite hand is
# already flicking out, so keep that hand's accent separate.
for m in (43.75, 44.125, 87.25, 87.625, 88, 88.1875):
    e.clear(m, m + .04, ('FLK',))
    head = next(n for n in source.notes if n.tick == e.t(m) and (m < 45 or not n.flick))
    e.cut(m, span(head.cell, head.width)[0])
    notes = [head] + [n for n in source.notes if e.t(m) < n.tick <= e.t(m) + 12 and n.trace]
    if m < 45:
        e.slide(*((n.tick/384, *span(n.cell, n.width), n in (head, notes[-1]))
                  for n in notes), ex=True, air='AIR')
    else:
        e.add('CHR', m, *span(head.cell, head.width))
        way = 'R' if m in (87.25, 88) else 'L'
        for n in notes[1:]: e.add('FLK', n.tick/384, *span(n.cell, n.width), flick=way)
e.note(86.90625, 4).flick = 'R'

# m44.875. Each tap leads into one arm of the cross. Keep the
# decreasing speed and take the gold tip on release. At 46.75 and
# 47.25 the gold taps similarly start the short alternating holds.
for m, key in ((44.875, 2), (44.875, 13), (46.75, 14), (47.25, 2)):
    e.cut(m, key)
    e.long(m, key).ex = True
e.cut(45.75, 14)

# m48-50. Each gold block starts at its own tap, alternating with
# a short hold. At 49.25 and 50.25 the outside flick goes against
# an unjudged flash to the other side. Draw the flash and keep the
# far critical trace as the second hand of the chord that follows.
e.long(48.5, 2).ex = True
for g in source.longs:
    if e.t(48.75) <= g.tick <= e.t(50.25) and not g.head:
        if g.kind == 'HLD':
            x, w = span(*g.points[0][1:3])
            e.cut(g.tick/384, x)
            e.hold(g.tick/384, g.last/384, x, w, ex=True)
        else:
            e.drop(g.tick/384, span(*g.points[0][1:3])[0])
            e.c.crushes.extend(trail(g))
e.cut(49.25, 6)  # This trace is under the preceding eight-key tail.

# m56. Right holds from the gold tap. Left follows the guide out
# of the flash, then sweeps through two widening runs to a right
# flick as the next left slide starts.
e.cut(56.1875, 10)
e.cut(56 + 76/384, 1)
rail = e.long(56.5, 1)
rail.points.insert(0, (e.t(56) + 76, 0, 7, True))
# The left trace overlaps the previous trace end just four
# ticks before it. Follow it directly across the speed jump.
left = e.long(55.6875, 6)
left.points.extend(rail.points)
left.air = 'AUR'
e.c.longs.remove(rail)

# m69. The short mirror is already drawn over the broad bend. Take
# the last up trace on the bend itself, beside the centre tap.
e.cut(69.75, 14)
e.long(69.25, 2).air = 'AIR'

# m72. Four ups move out from the centre through a slow scroll.
# Keep their spreading rays and use separate lifts, no plates.
for n in e.c.notes:
    if e.t(72.375) <= n.tick <= e.t(72.9375):
        n.kind, n.flick, n.air = 'CHR', '', 'AIR'
for g in source.longs:
    if g.kind == 'GUIDE' and (e.t(72.375) <= g.tick < e.t(73) or
                              g.tick in (e.t(76.25), e.t(88.625))):
        e.c.crushes.extend(trail(g))

# m73-76. The six gold slides stack on the right and are held
# together while left strikes and flicks. The falling traces on
# their tails are releases. A separate six-step sweep runs left.
# Mark the six guide centres so that their overlapping edges do
# not obscure the six releases underneath them.
for g in source.longs:
    if g.kind == 'GUIDE' and e.t(75.75) <= g.tick < e.t(76):
        e.draw(*((t/384, x + w/2) for t, x, w, _ in g.points), color='YEL')
for l in e.c.longs:
    if e.t(73.5) <= l.tick < e.t(76):
        l.ex = True
e.clear(75.75, 76.24)
run(76, 76 + 80/384)
e.long(76.25, 3).ex = True

# m78-79. Five distinct runs travel right in six steps each.
# Follow the narrow traces instead of hitting six taps over the
# first strip. The widening and receding steps behind them are
# a picture. Draw both edges, with the final lift at full width.
e.clear(78, 79.25)
e.c.longs = [l for l in e.c.longs if not e.t(78) <= l.tick < e.t(79.25)]
for g in source.longs:
    if e.t(78) <= g.tick < e.t(79.25):
        for side in (0, 1):
            e.draw(*((t/384, x + w*side) for t, x, w, _ in g.points), color='YEL' if g.ex else 'GRY')
for i in range(5):
    m = 78 + i/4
    run(m, m + 80/384)
last = e.long(79, 1)
last.points.append((e.t(79.25), 0, 16, True))
last.air = 'AIR'

# m80-83. The two gold traces on either side of the widening strip
# stay separate. At 81.25, 81.75 and 82 a thumb holds the middle
# while the outer fingers hit both sides. The strip does not need
# a third hand spanning its full width.

# m97-102. Both traces flick left where the runs end. Continue
# directly off the right slide at 99.375 without an extra head
# 46 ms later. Keep every jump of the final pair. Their shared
# centre marker is a release, not a full-width strike.
turn = e.long(97.75, 3)
turn.ex, turn.air = True, 'AUL'
tail = e.long(99.40625, 10)
rail = e.long(98.75, 9)
rail.points.extend(tail.points)
rail.air = 'AUL'
e.c.longs.remove(tail)
e.cut(102.5, 7)

# 11: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(11.6875, 8, 12, 11)
# 19: hold both slide releases up to the next chord.
e.line(19, 5, 19.25, 0)
e.line(19, 13, 19.25, 13)
# 33: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(33, 0, 33.1875, 0)
# 33: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(33.75, 11, 33.9375, 11)
# 44: open out from the paired flicks to the next chord.
e.line(44.6875, 3, 44.875, 0)
e.line(44.6875, 8, 44.875, 11)
# 62 and 65: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((62.625, 11, 12), (65.125, 0, 0)):
    e.line(m, x, m+0.1875, y)

# 73-75: enter each of the five spreading strips from its own gold
# strike. Preserve the intervening left lifts and all five paths
# after the last trace.
for i, (x, y) in enumerate(((4, 9), (3, 8), (1, 7), (0, 5), (0, 4))):
    e.lead_in(73.6875 + 3*i/8, x, 8, y)
save(e, 813, 33)
