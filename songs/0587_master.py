"""ルルブ MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m10 and 34: rub the full-width traces back and forth, then
# lift on the only up flick. m50: alternate hands through three
# actual full-width ups, leaving 300 ms per hand.
for m in (10, 34):
    e.note(m+.625, 7).flick = 'L'
    e.kind(m+.75, 7, 'CHR')
    e.air(m+.75, 7)
for m in (50.25, 50.375):
    e.air(m, 7)

# m17.5: the narrow tap walks a lane every 75 ms across the
# other slide. Keep it down through the last trace. Only the
# other hand releases up.
e.c.lines.clear()
e.cut(17.5, 4)
e.cut(18, 14)
e.slide((17.5, 3, 2), *((n.tick/384, *span(n.cell, n.width), n.tick == e.t(18))
                         for n in source.notes if n.trace and e.t(17.5) < n.tick <= e.t(18)))

# m42 and 67: both strips open in steps during the skip.
# Stay on the two halves as the trace starts narrow back
# into the shaking paths. Leave one or two ticks for the step
# so each hand still reaches its own outward flick.
for m in (42, 67):
    for x, dt in ((1, 1), (14, 2)):
        l = e.long(m, x)
        r = e.long(m+.75, x)
        l.points[-1] = (r.tick-dt, 0, 16, False)
        l.points.extend(r.points)
        l.air = r.air
        e.c.longs.remove(r)

# m54.5 and 61.25: the wider tap and second head are really on
# the first slide, so keep the full overlap.

# m85.5: two inward swipes share the last two broad traces.
# Split those at centre so the right hand also follows its guide.
e.clear(85.5, 85.63)
e.drop(85.5, 1)
for x, a, b, c, d in ((0, 1, 3, 4, 5), (12, 11, 9, 8, 8)):
    e.slide((85.5, x, 4), (85 + 17/32, a, 4, False), (85 + 18/32, b, 4, False),
            (85 + 19/32, c, 4, False), (85.625, d, 3))

# m98: the two arcs touch then pull apart via a shared trace.
# Take it on the existing tails and give the two fresh heads
# gold protection, since both arrive only 50 ms later.
e.cut(98 + 7/24, 6)
e.c.crushes = [q for q in e.c.crushes if q.tick//384 != 98]
for x, mid, head in ((1, 4, 4), (12, 8, 10)):
    e.long(98, x).points.append((e.t(98 + 7/24), mid, 4, True))
    e.long(98 + 1/3, head).ex = True

# m27/31: the staircase starts at the outside hold. The first
# moving step, like the later ones, has a trace head. Keep the
# hand down until the actual release after the width changes.
for m, x in ((27, 12), (31, 0)):
    hold = e.long(m, x)
    steps = e.long(m+.25, x)
    steps.points[:0] = [hold.points[0], (steps.tick-2, x, 4, False)]
    e.c.longs.remove(hold)

# 20-25: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((20.25, 11, 9), (22.25, 0, 3), (23.25, 8, 8), (24.25, 0, 0), (25.25, 8, 8)):
    e.line(m, x, m+0.25, y)
# 33 and 58: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((33.75, 11, 8), (58.75, 1, 5)):
    e.line(m, x, m+0.25, y)
# 35 and 38: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((35.25, 0, 0), (35.75, 11, 11), (38.25, 11, 9)):
    e.line(m, x, m+0.25, y)
# 81: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(81, 0, 81.25, 4)
# 82: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(82.75, 0, 83, 0)
# 93 and 95: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((93.75, 0), (95.25, 11)):
    e.line(m, x, m+0.375, x)
# 99: hold both slide releases up to the next chord.
e.line(99, 0, 99.25, 0)
e.line(99, 11, 99.25, 11)

# 96.5 and 97: mirror the half-width releases. Hand the
# sweeping strip across between the two outward flicks.
e.handoff(96.5, 8, 8)
e.handoff(97, 0, 8)
save(e, 587, 31)
