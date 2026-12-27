"""ときめきジェットコースター MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m12.75. Two separate taps guide the hands inward, one
# after the other. End the right strip before the jump to
# the left and use that left tap as the next head.
l = e.long(12.75, 13)
e.cut(12.875, 2)
e.c.longs.append(Long('SLD', [(e.t(12.875), 0, 4, True)] + l.points[5:]))
l.points = l.points[:4] + [(e.t(12.875), 7, 4, True)]

# m44.25. Both short swipes run inwards. At m51.5 the two
# simultaneous guides go right together and then left.
for a, b, side in ((44.25, 44.375, 'R'), (44.375, 44.5, 'L'),
                   (51.5, 51.55, 'R'), (51.75, 51.8, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(a) < n.tick <= e.t(b):
            n.flick = side

# m49-50 and 53-54. Each centre hit runs out through four
# or five traces three ticks apart. Sweep outwards in one motion
# while the opposite hand keeps its own lift at the edge.
for m in (49, 50, 53, 54):
    for i in range(4):
        a = m+.25+3*i/16
        if m < 53:
            e.cut(a, 7)
            e.clear(a, a+.04, ('FLK',))
        else:
            e.drop(a, 7)
        way = 'R' if m in (49, 54) else 'L'
        for n in source.notes:
            if n.tick == e.t(a) and not n.flick:
                e.add('CHR' if n.crit else 'TAP', a, *span(n.cell, n.width))
            elif e.t(a) < n.tick <= e.t(a)+15 and n.trace:
                e.add('FLK', n.tick/384, *span(n.cell, n.width), flick=way)

# m52, 77 and 85. Keep the gold starts of the returning
# curves. The double flicks at 76.125 and 76.875 are only
# 167 ms before another pair, so lift on the second each time.
for m, k in ((52.5, 1), (52.75, 13), (77.875, 2), (85.875, 13)):
    e.long(m, k).ex = True

# 12: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((12.25, 0), (12.5, 12)):
    e.line(m, x, m+0.25, x)
# 38: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(38.75, 0, 39, 0)

# 82: the left tap sweeps over two dots onto the next strip. Keep the
# right outward lift beside its head.
e.lead_in(82, 4, 12, 0)
save(e, 428, 31)
