"""十六歳の心臓 MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m14, 45, 47: these taps never flick up. The three traces on each
# guide drift by one lane at a time. Carry the tap along the ground
# and show the beats, leaving the other hand's taps and ups intact.
# Use one key per step on both halves, at a constant width.
e.c.lines.clear()
for m, x, start_x, step in ((14, 8, 8, 1), (14.25, 4, 3, -1), (14.5, 8, 8, 1),
                            (45, 0, 0, 1), (47, 11, 11, -1)):
    a = e.t(m)
    traces = [n for n in source.notes if a < n.tick <= a + 96 and n.trace]
    tail = span(traces[-1].cell, traces[-1].width)[0]
    e.cut(m, x)
    e.cut(m + .25, tail)
    e.slide(*((m + i/12, start_x + i*step, 5) for i in range(4)), ex=m >= 14.5)

# m1/5 and m25-99: the short swipes follow the guide even when they
# run towards the centre. At m28, 55, 59, 63, 67, 90, 91, 95 and 99
# the last trace is only 20 ms from a new head. Swipe straight onto
# that gold head. The other hand still takes the separate side flick.
for g in source.longs:
    if g.kind != 'GUIDE' or g.last - g.tick > 48:
        continue
    direction = 'L' if g.points[0][1] > g.points[-1][1] else 'R'
    if g.last - g.tick == 12 and not any(n.tick == g.last and n.trace for n in source.notes):
        e.long(g.last / 384, span(*g.points[-1][1:3])[0]).ex = True
    for n in e.c.notes:
        if g.tick < n.tick <= g.last and (n.kind == 'FLK' or
                n.kind == 'CHR' and n.tick == g.tick + 6):
            n.kind, n.flick = 'FLK', direction

# m65 and 97: restore the first leftward swipe of the fourth pair.
# It is just outside the moving right strip, like the preceding pair.
for m in (65.75, 97.75):
    e.add('FLK', m + 6/384, 4, 4)
    e.note(m + 6/384, 5).flick = 'L'

# m23/57/72/76 and 101: hits over layered or widening strips are in PJSK.
# m85: two overlapping arcs spread out from a single gold hit.
# Give the headless left branch a gold head under the same hand.
for branch in e.c.longs:
    if branch.tick == e.t(85):
        branch.ex = True

# m87: three 53 ms sweeps cross the shrinking strip. Keep the strip
# held with the other hand and flick right, left and right across it.
# Only the first stroke has a tap, even where the strip covers a step.
e.clear(87.375, 87.92)
e.drop(87.875, 0)
for m, way in ((87.375, 'R'), (87.625, 'L'), (87.875, 'R')):
    for n in source.notes:
        if e.t(m) <= n.tick <= e.t(m) + 16:
            e.add('FLK' if n.trace else 'CHR', n.tick/384, *span(n.cell, n.width), flick=way if n.trace else '')

# 20: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(20.75, 0, 21, 0)
# 29 and 30: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((29.25, 11, 9), (29.75, 8, 11), (30.25, 0, 4), (30.75, 3, 0)):
    e.line(m, x, m+0.25, y)
# 41-44: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((41.75, 12, 8), (42.75, 0, 4), (43.75, 12, 8), (44.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 77: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(77, 0, 77.25, 3)
# 101: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(101, 0, 101.25, 3)

# 50.5: the rightward stroke passes through all four keys of the tap
# beside the hold. Keep both the press and the release.
e.kind(50.5, 8, 'CHR')
save(e, 468, 31)
