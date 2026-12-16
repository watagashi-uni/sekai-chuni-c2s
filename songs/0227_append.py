"""ONESELF APPEND"""
from song import *
e = start()
# 11: "Yes" and "No" in small strokes on the held notes: written on them, a little taller
YES = [[(.7, 1), (2.4, .5), (2.4, 0)], [(4.1, 1), (2.4, .5)], [(6.4, .32), (8.4, .32)] + arc(7.4, .32, 1, .32, 0, 1.75, 12),
       [(10.6, .52), (9.8, .64), (9, .5), (10.6, .16), (9.8, 0), (8.9, .12)]]
NO = [[(6.8, 0), (6.8, 1), (9.8, 0), (9.8, 1)], arc(13.2, .34, 1.7, .34, 0, 2, 14)]
for m, lines in ((11.0625, YES), (11.3125, NO)): write(e, m, .125, lines)
# 34.625: a critical trace like those around it, rounded to 2 keys: 3 as well
e.kind(34.625, 11, 'CHR'); e.place(34.625, 11, 11, 3)
# 41-42: a slide that jumps from one side to the other every 1/16, with a trace over both at each
# jump: that is a scrub, left and right, over keys that narrow. The slide before it is a hold up to there.
l = e.long(40.75, 13); l.kind, l.points = 'HLD', [l.points[0], (e.t(41) - 6, 12, 4, True)]
e.clear(41, 42.01, ('FLK',))
for i in range(17):
    left = [0, 1, 3, 4, 5, 7, 8, 9, 9][i // 2]; w = max(5, round((16 - left) * .7))
    e.add('FLK', 41 + i/16, left if i % 2 == 0 else 16 - w, w, flick='L' if i % 2 == 0 else 'R')
# 54: five slides open one over the other from the middle to the whole field. A hand has the first;
# the heads of the others are hit left and right in turn.
for m, key, cell in ((54.125, 4, 3), (54.25, 9, 8), (54.375, 1, 0), (54.5, 13, 11)):
    e.drop(m, key)
    e.add('CHR', m, cell, 5)
# 68: the two long slides shake on their way: straight
for l in e.c.longs:
    if l.tick == e.t(66.75):
        spans = ((68.001, 68.218), (68.46, 68.612)) if l.at(e.t(68))[0] > 8 and l.at(e.t(67.5))[0] < 4 and l.at(e.t(68.4))[0] < 2 else ((68.272, 68.418),)
        l.points = [q for q in l.points if not any(e.t(a) < q[0] < e.t(b) for a, b in spans)]
save(e, 227, 33)
