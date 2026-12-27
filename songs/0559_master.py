"""おどりゃんせ MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m10-13.75. Both guides start on ordinary taps. Follow the
# one-lane oscillations on the ground and retain every tap and
# curved slide on the other side of the field.
e.c.lines.clear()
e.clear(10, 11.89, ('FLK',))
e.cut(10, 14)
e.cut(12, 1)
e.cut(13.75, 1)
for m, x, end in ((10, 12, 11.875), (12, 0, 13.75)):
    ns = [n for n in source.notes if n.trace and e.t(m) < n.tick <= e.t(end)]
    e.slide((m, x, 4), *((n.tick/384, *span(n.cell, n.width), n.tick == e.t(end)) for n in ns))

# m19.625 and 19.875. A three-tick guide gives the pickup a
# short swipe each way, as at 85.625 and 85.875.
for m, way in ((19.625, 'R'), (19.875, 'L')):
    tip = next(n for n in source.notes if n.tick == e.t(m) + 3 and n.trace)
    e.add('FLK', tip.tick/384, *span(tip.cell, tip.width), flick=way)

# m41.625 and 41.75. Both pairs close inwards from the gold taps.
for m in (41.640625, 41.765625):
    e.note(m, 5).flick = 'R'
    e.note(m, 10).flick = 'L'

# m53.5. The two taps are the heads of the outgoing pair.
e.cut(53.5, 6)
e.cut(53.5, 9)
e.long(53.5, 9).ex = True

# m82. Four unjudged figures count up the widening strip. The
# little colour blocks are strokes, including the short diagonals
# and the bars that join them. Draw one count, no extra heads.
e.c.crushes = [z for z in e.c.crushes if z.tick // 384 != 82]


def ink(i, *strokes):
    for stroke in strokes:
        e.draw(*((82 + i/8 + y/384, x) for x, y in stroke), color='BLK')
        # The original crossbars are three ticks thick. Give those
        # shallow strokes a second edge to keep them visible.
        for (x, y), (u, v) in zip(stroke, stroke[1:]):
            if abs(u - x) >= 3 and abs(v - y)*1.4 < abs(u - x):
                e.draw((82 + i/8 + (y-1)/384, x), (82 + i/8 + (v-1)/384, u), color='BLK')


# 壱
ink(0, [(2, 36), (13.5, 39)], [(7.8, 43), (7.8, 30)],
    [(3.5, 28), (12, 30)], [(2.4, 25), (1.3, 19)],
    [(2.2, 23), (14, 25), (13, 20)],
    [(10, 19), (7, 16), (4.7, 15)], [(4.7, 20), (4.7, 9), (5.5, 7),
    (10.6, 7), (11.7, 8), (12.2, 13)])
# 弐
ink(1, [(3, 35), (8.3, 37)], [(1.4, 28), (14.6, 31)],
    [(2.9, 20), (8.4, 22)], [(1.8, 9), (8.7, 14)],
    [(9.6, 42), (9.9, 26), (10.2, 19), (11.2, 12), (13.3, 6), (14.6, 12)],
    [(12.1, 41), (13.8, 36)])
# 参
ink(2, [(6.7, 43), (3, 35), (12.1, 37)], [(10.4, 41), (13.2, 33)],
    [(1.4, 26), (14.6, 29)], [(7.2, 34), (5.9, 27), (3.7, 21), (1, 17)],
    [(10, 28), (12, 22), (15, 18)], [(8.2, 23), (6.8, 20), (3.6, 17)],
    [(9.6, 18), (7.1, 14), (3, 11)], [(11.3, 14), (8.7, 10), (5.6, 7), (2.7, 5)])
# 肆
ink(3, [(3.1, 41), (3.1, 21)], [(3.1, 40), (7.2, 42)],
    [(3.1, 34), (6.4, 36)], [(3.1, 28), (6.4, 30)],
    [(1.4, 20), (7.5, 22)], [(3.8, 20), (1.9, 12), (7, 14)],
    [(5.3, 17), (7, 11)], [(6.1, 12), (4.7, 8), (2, 5)],
    [(8.4, 35), (13.6, 37), (13.6, 24)], [(7, 29), (15, 31)],
    [(8.4, 23), (13.6, 25)], [(8, 17), (14.1, 19)],
    [(7.6, 11), (14.8, 13)], [(11, 42), (11, 5)])

# m83.75. The single centre attack opens into two distinct
# outward flicks. Split the head between the two hands.
e.cut(83.75, 8)
for l in e.c.longs:
    if l.tick == e.t(83.75):
        l.points[0] = (l.tick, 5 if l.air == 'AUL' else 8, 3, True)

# 14-17 and 22-26: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((14.25, 11, 11), (15.25, 11, 11), (16.25, 0, 0), (17.25, 0, 3), (22.25, 9, 9),
                (23.25, 9, 9), (25.25, 1, 0), (26.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 14-16 and 22-26: alternate the flicks, starting on the right. Leave
# the ground notes to the opposite hand.
for m, x in ((14.75, 11), (16.75, 0), (22.75, 9), (26.75, 0)):
    e.line(m, x, m+0.25, x)
# 27 and 29: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((27.25, 0, 0), (29.25, 8, 9)):
    e.line(m, x, m+0.25, y)
# 54 and 56: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((54.75, 0, 0), (56.75, 12, 8)):
    e.line(m, x, m+0.25, y)
# 69: open out from the paired lifts to the next chord.
e.line(69.5, 5, 69.75, 3)
e.line(69.5, 8, 69.75, 11)
save(e, 559, 32)
