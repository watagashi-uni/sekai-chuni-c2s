"""メズマライザー MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m0 and 88: the first and last side flicks are 405 ms apart.
# At m88 take the preceding full-width up with the right hand.
e.air(.125, 12, 'AUR')
e.air(88.125, 1, 'AUL')

# m24: the zero-length hit is the start of the long strip.
# m8-12, 24, 40-41 and 49-53: keep the keys on the strips
# and the full widening of the underlying slides.
e.cut(24, 5)

# m71: the wide right flicks now enclose three 81 ms taps
# each, played with alternating hands. Lift before the run,
# keeping every hit up to the split. m72: one gold hit feeds both branches.
for m in (71.25, 71.5, 71.75):
    e.air(m, 8, '')
for l in e.c.longs:
    if l.tick == e.t(72):
        l.ex = True

# m74-86: each lead-in is a tap (often a zero-length hold),
# a trace six ticks later, then the moving strip or short hold.
# Trace the approach from the actual hit. At the other end the
# matched trace pair sweeps off the strip to a real side flick.
# Keep the intervening curves, all independent taps and the
# overlapping accents across the holds in m81-82 and 85-86.
def trace(t):
    n, = [n for n in source.notes if n.tick == t and n.trace]
    return (t, *span(n.cell, n.width), bool(n.flick))

for m, key, out in (
    (74, 12, 'R'), (74.25, 1, 'L'), (74.625, 1, ''), (74.875, 12, 'R'),
    (75.5, 7, ''), (76, 12, 'R'), (76.5, 12, 'R'),
    (77.875, 7, ''), (78.125, 7, ''), (78.375, 7, ''),
    (78.625, 1, 'L'), (80, 8, 'L'), (80.5, 8, 'R'),
    (81, 12, 'R'), (81.25, 1, 'L'), (81.5, 12, 'R'),
    (84, 8, 'R'), (84.5, 8, 'L'), (85, 1, 'L'), (85.25, 12, 'R'), (85.5, 1, 'L')):
    a = e.t(m)
    n = e.note(m, key)
    e.cut(m, key)
    e.clear(m + 1/64, m + 2/64)
    l, = [l for l in e.c.longs if l.tick == a+12]
    l.kind = 'SLD'
    l.ex = n.kind == 'CHR'
    l.points[:0] = [(a, n.cell, n.width, True), trace(a+6)]
    if out:
        b = l.last
        e.clear(b/384, (b+13)/384, ('FLK',))
        l.points.extend([trace(b+6), trace(b+12)])
        l.air = 'AU' + out

# m78.875: the left hand flicks away at the same moment the
# right taps. The last two traces go with the new right tap,
# not back across the field from the departing left hand.
e.drop(78 + 55/64, 4)
e.cut(78.875, 11)
e.slide((78.875, 9, 7), (78 + 57/64, 7, 6, False), (78 + 58/64, 4, 7))

# m86.875: both hands leave the central gold hit. Continue the
# left trace straight onto the curve, and the right to the edge.
e.clear(86.875, 86.91)
left = e.long(86 + 58/64, 1)
left.points[:0] = [(e.t(86.875), 4, 4, True), (e.t(86)+342, 1, 7, False)]
left.ex = True
e.slide((86.875, 8, 4), (86 + 57/64, 8, 7, False), (86 + 58/64, 9, 7), ex=True)
save(e, 531, 31)
