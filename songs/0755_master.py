"""初音狂奏曲第01番「彗惺」 MASTER"""
from song import *
from draft import approach, path, span
e = start()
source = load_pjsk(sys.argv[1])

# 0.5-1: two sweeps to the right, the first leaving the wide tail.
# Stay on the ground through all the steps. Only the second ends up.
# None of the eight lines in the draft actually begins on a lift.
e.c.lines.clear()
e.cut(.5, 1)
e.cut(.75, 13)
for i, (x, w) in enumerate(((3, 5), (5, 6), (8, 5), (11, 5)), 1):
    e.add('FLK', .5 + i/16, x, w, flick='R')
e.air(1, 8)

# 3-5, 25-32, 43-58, 78, 97, 99, 114-117 and 128-129:
# the short brushes follow their guides, even towards centre. In 97
# and 99 the critical traces are swipes 17-34 ms after a real attack,
# not a second strike on gold. Keep those attacks where PJSK puts them.
for g in source.longs:
    if g.kind != 'GUIDE': continue
    m = g.tick / 384
    if not (m in (.75, 3.25, 3.625, 4.75, 4.875, 25.5, 27.25, 29.5, 32.5,
                  55, 55.5, 78.5, 78.75, 99.25, 99.375, 114, 114.5, 128, 128.5, 129)
            or 43 < m < 45 or 58 <= m < 58.5 or 97.25 <= m < 98 or 117 <= m < 117.5):
        continue
    start_x, end_x = (x + w / 2 for _, x, w, _ in (g.points[0], g.points[-1]))
    for n in e.c.notes:
        if g.tick < n.tick <= g.last and (n.kind == 'FLK' or
                n.kind == 'CHR' and (97.25 <= m < 98 or m in (99.25, 99.375))):
            n.kind, n.flick = 'FLK', 'L' if end_x < start_x else 'R'

# 5 and 6: at 205 ms per accent the same hand can take every other
# lift. Keep all the short holds underneath.
e.air(5.3125, 1, 'AUL')
e.air(6.3125, 10, 'AUR')

# 7-8, 25, 29, 39, 91, 126 and 134: the tap over each headless
# curve starts it. The wide side arrows run along the narrowing edge,
# so the hands have to stay on the surface. Leave the 39.25 tap timed.
for m, k in ((7, 9), (7.5, 5), (8, 14), (8.5, 6), (8.75, 9), (25, 7), (29, 7),
             (39.25, 7), (91, 2), (91, 13), (126, 2), (126, 13), (134, 7)):
    e.cut(m, k)
    e.long(m, k).ex = m != 39.25
# 19: keep the hold stationary up to the step to the right, where
# the real sideways trace is rubbed along it.
e.long(18.875, 6).points.insert(1, (e.t(19) - 2, 4, 8, False))

# m36.25: a real centre tap between the two arcs. The right
# hand is already following the return from the right edge.
# Taper that edge into a relay, with three keys clear on the
# left for the tap. Open back to full width over an eighth.
l = e.long(33, 12)
t = e.t(36.25)
i = next(i for i, q in enumerate(l.points) if q[0] == t)
j = next(i for i, q in enumerate(l.points) if q[0] == e.t(36))
arc_in = approach(l.points[j:i+1][::-1], 8, 3, e.c.notes)
l.points[j:i+1] = [*reversed(arc_in), (t + 48, 5, 6, False)]
n = e.note(36.25, 8)
n.kind, n.cell, n.width = 'CHR', 5, 3
# 39.75: the returning curve ends under a real centre tap.
# Show the gap and keep the ExTAP protection against the moving hand.
e.restrike(39.75, 7)
e.kind(39.75, 7, 'CHR')
# 37.25: a long three-way rub after the release, ending in an up
# flick at 38. Show every step of the free hand beside the moving strip.
e.clear(37.25, 38.01, ('FLK',))
for n in source.notes:
    if n.trace and e.t(37.25) < n.tick <= e.t(38):
        direction = 'L' if e.t(37.5) < n.tick <= e.t(37.75) else 'R'
        e.add('FLK', n.tick / 384, *span(n.cell, n.width), flick=direction)
e.air(38, 11)
# 38.25: sweep back left towards the next slide with the same hand.
e.add('FLK', 38 + 1/3, 7, 6, flick='L')
e.add('FLK', 38 + 5/12, 3, 6, flick='L')
e.long(38.5, 1).ex = True

# 59.5, 73, 118.5, 127-128: follow the grounded guides through all
# the turns. Keep the alternating taps on the far side at 73. At 127
# and 127.5 the free hand lifts from the exposed half of a full tap.
for g in source.longs:
    if g.kind != 'GUIDE': continue
    m = g.tick / 384
    if m not in (59.5, 73, 118.5, 127, 127.5): continue
    pts = path(g)
    e.cut(m, pts[0][1])
    e.cut(g.last / 384, pts[-1][1])
    e.c.longs.append(Long('SLD', pts, ex=g.ex, air='AIR' if m == 118.5 else ''))
for m, x in ((127.25, 0), (127.75, 9)):
    n = e.note(m, x)
    n.kind, n.flick, n.air = 'CHR', '', 'AIR'

# 62: keep the right lift at the end of the run. Both hands alternate
# on the three taps between each pair of accents.
for m in (62, 62.25, 62.5): e.air(m, 12, '')

# 65 and 66: moving critical traces from a tap, including every two-key
# step. The two hands sweep separately at 65.625. At 67 leave the new
# head on the left intact and keep the other hand's lift.
for m, end, k in ((65, 65.25, 2), (65.5, 65.625, 13), (65.625, 65.75, 2)):
    if m == 65.5: e.drop(65.5, k)
    else: e.cut(m, k)
    if m == 65: e.cut(65.25, 7)
    head = next(n for n in source.notes if n.tick == e.t(m) and not n.trace)

    # 65: retain each broad head, narrowing to a three-key stroke.
    traces = [n for n in source.notes if n.trace and e.t(m) < n.tick <= e.t(end)]
    cells = {65: (3, 4, 5, 6), 65.5: (10, 9, 8), 65.625: (3, 4, 5)}
    e.slide((m, *span(head.cell, head.width)),
            *((n.tick/384, x, 3) for n, x in zip(traces, cells[m], strict=True)), ex=True)
# 66.25: the free hand sweeps back and forth across the moving
# strip. Keep the five legs and all fifteen traces before the new head.
run = [n for n in source.notes if n.trace and e.t(66.25) < n.tick < e.t(67)]
for n, way in zip(run, 'LLLLRRRLLRRRLLL', strict=True):
    e.add('FLK', n.tick/384, *span(n.cell, n.width), flick=way)
e.long(67, 2).ex = True
# 69 and 129: brushes arrive just before a real hold or slide head.
for m, k in ((69.375, 1), (69.625, 13), (69.875, 1), (98, 1), (129.0625, 8)):
    e.long(m, k).ex = True

# 72 and 83: both hands can just stay at the edges as the traces
# shrink and grow, then lift together at the real up flicks.
for m, end in ((72, 72.25), (83, 83.75)):
    e.clear(m, end + .01)
    for side in (0, 1):
        pts = [(n.tick / 384, *span(n.cell, n.width)) for n in source.notes
               if e.t(m) <= n.tick <= e.t(end) and (n.cell >= 8) == side]
        e.slide(*pts, ex=True, air='AIR')

# 75.5-76: the right edge has nine consecutive up flicks, always
# covering the outer five keys. Follow the changing widths on a single
# line. Its start and end take the first and last, plates the seven
# intervening strokes. The left slide lifts beside it at 76.
up = [(n.tick / 384, *span(n.cell, n.width), 5) for n in source.notes
      if e.t(75.5) <= n.tick <= e.t(76) and n.trace and n.flick == 'U']
assert len(up) == 9
e.clear(75.5, 76.01, ('FLK',))
e.add('CHR', 75.5, 5, 11)
e.line(75.5, 12, 76, via=up[1:-1])
e.plates(*up[1:-1])

# 89.75 and 99.625: two outward rubs follow too soon to lift first.
for m, k in ((89.75, 5), (89.75, 10), (99.625, 8)): e.air(m, k, '')
# 91.5: both curves cover the central trace. Keep the two actual
# outward strokes four ticks later. At 92.875 the right hand can lift
# between the left at 92.75 and the left taking the centre at 93.
e.cut(91.5, 7)
e.air(92.875, 14)

# 98.25: three moving runs, with a turn in the middle one. The
# hands rub in opposite directions at the two overlaps and lift
# only at the end of the last run.
e.swipe(98.25, 5, 'R')
e.swipe(98.34375, 2, 'RRRRLLL')
e.long(98.5, 14).air = 'AIR'
e.swipe(98.5, 14, 'L')
# 100-104: the centre never releases. Four six-tick brushes pass
# across it in alternating directions. Preserve the wide pulse at 102
# and remove the four spurious heads three ticks before each handoff.
l = e.long(100, 13)
for i in range(4):
    m = 100.5 + i
    part = e.long(m - 3/384, 8)
    e.c.longs.remove(part)
    l.points.extend(part.points[1:])
    for n in e.c.notes:
        if n.kind == 'FLK' and abs(n.tick - e.t(m)) <= 3:
            n.flick = 'L' if i % 2 else 'R'
# 109: the two small gold traces during the stop are on the centre
# keys. Keep both visible as gold, with no action above the slow scroll.
for m in (109, 109.5): e.kind(m, 7, 'CHR')

# 3, 121 and 125: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((3, 0, 0), (3, 11, 7), (121.75, 0, 0), (121.75, 9, 11), (125.75, 0, 0), (125.75, 8, 8)):
    e.line(m, x, m+0.25, y)
# 9 and 47: carry the left-hand flicks to the next taps while the right
# hand takes the offbeats.
for m in (9, 47.25, 47.75):
    e.line(m, 0, m+0.25, 0)
# 13 and 14: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((13.25, 9), (13.75, 0), (14.25, 9)):
    e.line(m, x, m+0.25, x)
# 23, 60, 72 and 83: hold both lifts through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((23, 0, None), (23, 11, 11), (60.25, 0, None), (60.25, 9, 8), (72.25, 0, 0),
                (72.25, 9, None), (83.75, 0, None), (83.75, 8, 11)):
    e.line(m, x, m+0.25, y)
# 124: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(124, 0, 124.25, 0)
e.line(124, 8, 124.25)

# 25-32, 55, 114 and 128: the last brush and next tap share all their
# keys, only 68 ms apart. Keep both strokes and the original
# intervening tap on the free side.
for m, x in ((25.625, 5), (27.375, 9), (32.8125, 0),
             (55.125, 5), (55.625, 0), (114.125, 5), (114.625, 11),
             (128.125, 7), (128.625, 12)):
    e.kind(m, x, 'CHR')
# 58 and 117: each hand strikes where its own previous
# swipe ended while the other is playing. Keep the eight
# returns and the shorter mirrored pair on their own beats.
for i, x in enumerate((0, 8, 3, 11, 0, 8, 1, 8)):
    e.kind(58.125 + i/16, x, 'CHR')
e.kind(117.5, 8, 'CHR')
e.kind(117.5625, 3, 'CHR')
save(e, 755, 34)
