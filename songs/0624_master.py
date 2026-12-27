"""チルノのパーフェクトさんすう学園 MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m7: one gold hit expands and divides into two curves in
# eight ticks. Start both there and follow all three steps.
e.cut(7, 7)
for side, x in enumerate((1, 14)):
    l = e.long(7 + 1/48, x)
    l.ex = True
    l.points[:0] = [(e.t(7), 5 + 3*side, 3, True),
                    (e.t(7)+2, 4 + 4*side, 4, False),
                    (e.t(7)+4, 3 + 5*side, 5, False),
                    (e.t(7)+6, 1 + 8*side, 6, False)]

# m11: the narrow gold traces walk right and back. Stay
# down on the short stationary guide before sweeping right
# again. There is no up flick at the turn.
e.c.lines.clear()
e.clear(11.125, 11.89)
e.drop(11.75, 2)
e.slide(*[(n.tick/384, *span(n.cell, n.width), n.tick/384 in (11.125, 11.25, 11.5, 11.75, 11.875))
          for n in source.notes if e.t(11.125) <= n.tick <= e.t(11.875)], ex=True)

# m25 and 81: four wide flicks alternate right/left every
# 168 ms, with a full 335 ms for each hand to return.
for bar in (25, 81):
    for i in range(4):
        e.air(bar+.5+i/8, 9 if i == 0 else 7, 'AU'+'RL'[i%2])

# m33 and 89: take the headless branches on the real starts.
# At m37 the second strand shares the left start. Both are on
# the right by the time the other hand lifts off the wide tail.
e.cut(33.4375, 7)
for x in (1, 12):
    e.cut(89 + 7/16, x)
for l in e.c.longs:
    if l.tick == e.t(33.4375) or (l.tick == e.t(89.4375) and l.points[0][1] == 0):
        l.ex = True
    if l.tick == e.t(37) and l.air == 'AUR':
        l.ex = True
e.cut(37.75, 9)
e.long(36.5, 13).air = 'AIR'
# m39: keep the three original gold accents over the narrow strip.

# m40: the decoration on the left pulses between four lanes
# and one, alternating its fixed edge. Trace the moving steps.
# m44: each of the four little corner strokes has two arms.
e.c.crushes = [q for q in e.c.crushes if q.tick//384 not in (40, 44, 56, 57)]
for g in source.longs:
    if g.tick//384 == 40 and not g.head:
        right = (g.tick % 96 == 0)
        e.draw(*((t/384, x+w-.55 if right else x+.55) for t, x, w, _ in g.points), color='BLK')
for m, left in ((44.5, 9.4), (44.75, .1)):
    for sign in (-1, 1):
        x = left + 3.2 + sign*1.3
        for a, b in ((24, 39), (72, 57)):
            e.draw((m+a/384, x), (m+b/384, x), (m+b/384, x+sign*1.25), color='BLK')

# m46: each tap sweeps onto a short hold and returns to its
# edge. Then two independent narrow guides meet at the seam
# and a third runs across. Start each from its own tap.
e.clear(46, 47)
for m, x, mid, hold in ((46, 0, 1, 4), (46.125, 11, 9, 10)):
    l = e.long(m + 1/64, hold)
    l.kind = 'SLD'
    l.points[:0] = [(e.t(m), x, 5, True), (e.t(m)+3, mid, 6, False)]
    l.points.extend([(e.t(m)+99, mid, 6, False), (e.t(m)+102, x, 5, True)])
e.drop(46.5, 1)
e.drop(46.75, 1)
for m, x, w, end in ((46.5, 0, 3, 46.625), (46.625, 8, 3, 46.75), (46.75, 0, 5, 47)):
    e.slide((m, x, w), *((n.tick/384, *span(n.cell, n.width), n.tick == e.t(end))
                          for n in source.notes if n.trace and e.t(m) < n.tick <= e.t(end)))

# m49: four narrow left-moving groups, 84 ms a step. Keep the
# isolated left chord, and lift on the last trace beside m50.
e.clear(49 + 1/384, 50.01)
e.cut(49, 14)
for i in range(4):
    a = e.t(49) + 96*i
    b = a + (96 if i == 3 else 72)
    e.slide(*[(n.tick/384, *span(n.cell, n.width), n.tick in (a, b))
              for n in source.notes if n.trace and a <= n.tick <= b],
            ex=True, air='AIR' if i == 3 else '')

# m56-57: the variable-width strokes are a circled 1, 2 and 9.
# Keep both real strips and releases under each picture.
for m, high, x, r, digit in ((56, .25, 6, 5.25, 1), (56.5, .25, 10, 5.25, 2),
                             (57, .5, 8, 6.8, 9)):
    write(e, m, high, [arc(x, .5, r, .4, 0, 2, 32)])
    shape = FIGURES[digit]
    if digit == 2:
        # Keep the foot of the 2 visible even at the shorter height.
        shape = [shape[0][:-2] + [(-.9, .07), (.95, 0)]]
    write(e, m + .22*high, .56*high, shape, x=x, wide=r*.4)

# m61: the last trace lifts at centre after the wide sweep.
# m73: the real gold accent starts the slowing full hold.
# Strike its gold head once, keeping the trace under the hand.
e.long(61, 10).ex = True
e.long(61, 10).air = 'AIR'
e.cut(73, 8)
e.long(73, 8).ex = True

# 26 and 28: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((26.375, 0), (28.375, 12)):
    e.line(m, x, m+0.25, x)
# 33 and 55: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((33.75, 0, 0), (33.75, 13, 12), (55.75, 0, 0), (55.75, 8, 5)):
    e.line(m, x, m+0.25, y)
# 43: carry the right-hand slide releases to the next slides while the
# left hand takes the long notes.
for m in (43, 43.5):
    e.line(m, 9, m+0.25, 9)
# 48: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((48, 12), (48.5, 0)):
    e.line(m, x, m+0.25, x)
# 50: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(50, 0, 50.25, 0)
# 54: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(54, 0, 54.25, 4)
# 70: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(70.25, 11, 70.625, 8)

# 83.25 and 85.25: two separate strokes in each mirrored
# turn. Strike between the outer tips on the way back, leaving
# the first hand over its tap.
for m in (83.25, 85.25): e.handoff(m, 5, 6)
save(e, 624, 31)
