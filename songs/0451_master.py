"""熱異常 MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m1-15. The slow guides start on ground taps. Follow each trace
# to its own keys, leaving the answering taps in the other hand.
# Stop at the last trace before a new hit on the same side.
e.c.lines.clear()
for m, key, count in ((1.5, 2, 3), (3.625, 4, 2),
                      (6, 13, 3), (6.5, 3, 3), (7, 6, 3), (7.5, 9, 2),
                      (9.5, 13, 3), (11.625, 11, 2),
                      (14, 2, 3), (14.5, 10, 3), (15, 9, 3)):
    a, b = e.t(m), e.t(m + count/8)
    head = e.note(m, key)
    e.c.notes.remove(head)
    steps = [n for n in source.notes if a < n.tick <= b and n.trace]
    for n in steps:
        e.c.notes = [h for h in e.c.notes if h.tick != n.tick or h.kind not in ('FLK', 'CHR')]
    e.slide((m, head.cell, head.width),
            *((n.tick/384, *span(n.cell, n.width), n.tick == b) for n in steps))
e.kind(15.5, 5, 'TAP')

# m24, 32, 41 and 49. Keep the separate real taps over the wide
# curves. At m59-64 one hand lifts while the opposite hand moves
# from the edge inwards, even when the last trace reaches the lift.
for m, direction in ((59, 'R'), (59.5, 'R'), (61, 'L'), (61.5, 'L'), (62.75, 'R'),
                     (63, 'L'), (63.25, 'R'), (63.5, 'L'), (63.75, 'R'), (64, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m) + 12:
            n.flick = direction

# m70.375. Both parallel guides run left. Keep the separate swipes.
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(70.375) < n.tick <= e.t(70.5):
        n.flick = 'L'

# m71-74. Each short hold releases into a paired leftward swipe.
# Run the two hands through all the original steps, even at 3 ticks
# apart, with only one new attack. At 74.1875 the moving right
# slide leads instead, and the left tap joins it for a double lift.
for m in (71.125, 71.875, 72.625, 73.375, 74.1875):
    final = m == 74.1875
    held = e.long(m, 14 if final else 7, end=True)
    tap = e.note(m, 7 if final else 13)
    e.c.notes.remove(tap)
    e.clear(m, m + .04, ('FLK',))
    held.kind = 'SLD'
    new = Long('SLD', [(tap.tick, tap.cell, tap.width, True)], ex=final or tap.kind == 'CHR')
    e.c.longs.append(new)
    traces = [n for n in source.notes if n.trace and e.t(m) < n.tick <= e.t(m) + 12]
    for t in sorted({n.tick for n in traces}):
        pair = sorted((n for n in traces if n.tick == t), key=lambda n: n.cell)
        for line, n in zip((new, held) if final else (held, new), pair):
            line.points.append((t, *span(n.cell, n.width), t == e.t(m) + 12))
            if n.flick == 'L':
                line.air = 'AUL'

# m90.375. Keep the widening end of the last slide through the
# scroll jump. Its end does not call for an extra lift.

# 0 and 5: alternate the flicks over the rests, starting on the right.
for m, x, y in ((0.5, 9, 11), (5.5, 4, 5)):
    e.line(m, x, m+0.25, y)
# 2 and 10: alternate the hold releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x, y in ((2.375, 11, 13), (10.375, 0, 0)):
    e.line(m, x, m+0.625, y)
# 8 and 13: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((8.75, 3, 1), (13.125, 12, 8)):
    e.line(m, x, m+0.25, y)
# 18: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(18.5, 4, 18.75, 0)
# 66: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(66.5, 0, 66.75)
e.line(66.5, 8, 66.75, 11)
# 87: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(87.375, 1, 87.75, 4)
save(e, 451, 32)
