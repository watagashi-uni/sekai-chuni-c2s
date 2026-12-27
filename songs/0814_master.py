"""こわれちゃった！！ MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

# 1 and 102: the zero-length holds are the attacks on the glitch
# slides. Each gold trace at the far end is a release. Keep every jump.
for m, end, k in ((1, 1.75, 1), (1, 1.75, 14), (102, 102.75, 8)):
    e.cut(m, k)
    e.cut(end, k)

# 21-22: the short swipe continues left from the right edge.
for m in (21.25, 21.75, 22.25): e.note(m + 1/64, 10).flick = 'L'
# 29 and 54: the little flashes have traces at their heads. Keep
# separate short holds and the three travelling sweeps, all gold.
for m, k in ((29, 14), (29.125, 5), (29.25, 10), (29.5, 1), (54.25, 2), (54.75, 1)):
    e.long(m, k).ex = True
e.clear(29.87, 30)
e.hold(29.875, 29.9375, 13, 3, ex=True)
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(54) <= n.tick < e.t(55): n.flick = 'R'
# 33 and 63.75: same-key traces prolong gold taps. Preserve the
# brief attacks, including the two-tick pair.
for m, k in ((33.375, 1), (33.75, 12), (63.75, 1), (63.75, 12)):
    e.long(m, k).ex = True

# 34.75, 64-65, 74, 78, 82 and 86: gold taps start headless curves.
# At 64-65 preserve all the tiny oscillations and absorb the matching
# final traces into the release rather than striking the key twice.
for m, k in ((34.75, 10), (64.5, 9), (64.75, 5), (65.25, 7), (65.75, 9),
             (74, 1), (74.25, 10), (74.5, 1), (78, 13), (78.25, 4), (78.5, 13),
             (82, 13), (82.5, 13), (86, 1), (86.5, 1)):
    e.cut(m, k)
    e.long(m, k).ex = True
    if 64 <= m < 66: e.cut(m + .125, k)

# 42: both fast runs descend to the left. The two-key critical
# traces between the wider steps are also rubbed in that direction.
for n in e.c.notes:
    if e.t(42.25) <= n.tick <= e.t(42.75):
        n.kind, n.flick = 'FLK', 'L'

# 51, 51.5, 61.25 and 61.75: a gold tap and one or two up traces
# on it. Lift on the attack, with no one-key remnant beneath the flicks.
for m, cells in ((51, ((0, 7), (9, 7))), (51.5, ((0, 8), (8, 8))),
                 (61.25, ((0, 8),)), (61.75, ((7, 9),))):
    e.clear(m, m + .01)
    for x, w in cells: e.add('CHR', m, x, w, air='AIR')

# 59, 75, 79, 83 and 87: follow the inward swipes from one edge
# towards centre, while the other hand lifts on its own tap.
for m, k, side in ((59.25, 5, 'R'), (75, 5, 'R'), (79, 10, 'L'),
                   (83, 10, 'L'), (87, 5, 'R')):
    e.note(m + 1/64, k).flick = side
# 62.5: the left takes the first broad accent and the one at 63.
# The right hand plays the little swipes in between.
e.air(62.5, 1, 'AIR')

# 67.125-67.5: three real taps each launch eight traces anchored
# on the same edge. Preserve the pulsating width on each short strip,
# including the new head halfway through the second draft slide.
e.clear(67.125, 67.5)
e.drop(67.25, 6)
for m in (67.125, 67.25, 67.375):
    notes = [n for n in source.notes if (n.tick == e.t(m) and not n.trace)
             or (e.t(m) < n.tick <= e.t(m + .125) and n.trace)]
    e.slide(*((n.tick / 384, *span(n.cell, n.width), n in (notes[0], notes[-1]))
              for n in notes), ex=True)

# 73.6875: the second sweep ends in a real lift on the free side.
e.long(73.6875, 1).ex = True
e.long(73.6875, 1).air = 'AIR'
# 77.5: the two taps each lead out and back in four steps.
# Rub through both turns and lift on the second return at 78.
e.clear(77.5, 78.01)
for m, ways in ((77.5, 'LLRR'), (77.75, 'RRLL')):
    head, = [n for n in source.notes if n.tick == e.t(m) and not n.trace]
    e.add('CHR' if head.crit else 'TAP', m, *span(head.cell, head.width))
    traces = [n for n in source.notes if n.trace and head.tick < n.tick <= e.t(m + .25)]
    for n, way in zip(traces, ways, strict=True):
        e.add('FLK', n.tick/384, *span(n.cell, n.width), flick=way, air='AIR' if n.tick == e.t(78) else '')
# 75-87: each dense round trip flicks outwards where it finishes.
for m, k, side in ((75.25, 12, 'AUR'), (79.25, 1, 'AUL'),
                   (83.25, 1, 'AUL'), (87.25, 12, 'AUR')):
    l = e.long(m, k)
    l.air = side
    if m > 83: l.ex = True
e.air(76, 5, 'AIR')

# 77 and 85: each tap covers the trace 30 ms later. Keep the
# alternating attacks and give each its own short hold. A wider
# trace still includes all the tapped keys.
for base in (77, 85):
    for i in range(8):
        m = base + i/16
        n = next(n for n in e.c.notes if n.tick == e.t(m))
        e.clear(m, m + .04)
        e.hold(m, m + 1/32, n.cell, n.width, ex=n.kind == 'CHR')
e.long(85.5, 4).ex = True

# 81 and 89: the up traces move across the field every 30 ms, so
# keep the exact zigzag and lift at its exit. At 81 preserve the
# preceding gold tap. At 89 a second hand mirrors it on every other
# step and continues along the plain guide, with no lift at 89.5.
e.drop(80.9375, 6)
e.add('CHR', 80.9375, 4, 4)
e.cut(81, 2)
e.clear(89, 89.751, ('FLK',))
e.cut(89, 0)
e.cut(89.5, 13)
e.cut(89.75, 13)
e.c.lines.clear()
for m in (81, 89):
    notes = [n for n in source.notes if e.t(m) <= n.tick <= e.t(m + .5) and n.trace and n.flick == 'U']
    e.slide(*((n.tick / 384, *span(n.cell, n.width), n in (notes[0], notes[-1]))
              for n in notes), ex=True, air='AIR')
plain = [n for n in source.notes if e.t(89) <= n.tick <= e.t(89.75) and n.trace and not n.flick]
e.slide(*((n.tick / 384, *span(n.cell, n.width), n in (plain[0], plain[-1]))
          for n in plain), ex=True)

# 90-91.5: a single critical tap splits into two shaking branches.
# Divide its head between the hands and leave the entire glitch intact.
e.cut(90, 7)
for l in e.c.longs:
    if l.tick == e.t(90):
        l.points[0] = (l.tick, 5 if l.points[-1][1] == 0 else 8, 3, True)
        l.ex = True

# 103.75: a six-step sweep starting on a trace. 104.875: the last
# run widens to a genuine full-width up flick at 105.25. The following
# 5x glitch is entirely unjudged. Draw both edges through all its
# jumps rather than requiring the hand to hold after flicking up.
e.long(103.75, 1).ex = True
last = e.long(104.875, 1)
e.drop(105.25, 8)
last.ex, last.air = True, 'AIR'
flash = next(l for l in source.longs if l.tick == e.t(105.25) + 1)
e.c.crushes.extend(trail(flash))
# 27.375 and 30.5: six adjacent steps in 80 ms. The trip back
# starts with a real gold tap. Both fit in a single sideways swipe.
e.swipe(27.375, 1, 'R')
e.swipe(30.5, 14, 'L', head='CHR')

# 14: carry the right slide release straight up to the next hold.
e.line(14.75, 14, 15, 13)
# 18: hold both slide releases up to the next chord.
e.line(18.5, 1, 18.75, 0)
e.line(18.5, 12, 18.75, 11)
# 37 and 64: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((37.75, 12, 9), (64, 11, 8), (64.25, 3, 0)):
    e.line(m, x, m+0.25, y)
# 48: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(48.5, 12, 48.75, 8)
# 56 and 57: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((56, 8, 12), (56.5, 0, 0), (57, 11, 12), (57.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 74 and 78: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((74.25, 0, 0), (78.25, 9, 8)):
    e.line(m, x, m+0.25, y)

# 58.5: retain all four alternating side flicks. At 76.25 the right
# takes the offbeat after each chord, leaving the left free for the
# three ups 239 ms apart.
e.air(58.5, 7, 'AUR')
e.air(58.625, 0, 'AUL')
e.air(76.25, 3)

# 44-47: the taps change sides after each new attack in
# the middle. Bring that hand in to the open side of the tip,
# freeing the opposite one for its tap. Follow the widening at 46.
e.long(44, 5).ex = True
for m, x, w in ((44.375, 5, 2), (44.875, 9, 2), (45.125, 5, 2),
                (45.375, 9, 2), (45.625, 5, 2), (46, 9, 3),
                (46.375, 4, 3), (46.625, 9, 3), (46.875, 4, 3)):
    e.handoff(m, x, w)
# 48-50: the same exchanges now follow the curves. Keep
# the left and right edge hits clear through the slowdown.
e.long(48, 5).ex = True
for m, x in ((48.375, 3), (48.875, 7), (49.125, 3), (49.375, 12), (49.625, 3)):
    e.handoff(m, x, 4)

# 62.75: the right hand takes both pairs of quick swipes.
# The left is free to lift on all three accents, 240 ms
# apart. Protect the broad middle one from the first brush.
e.kind(62.75, 0, 'CHR')
e.air(62.75, 0)
save(e, 814, 34)
