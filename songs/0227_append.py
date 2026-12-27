"""ONESELF APPEND"""
from song import *
e = start()
# 11: "Yes" and "No" in small strokes on the held notes: written on them, a little taller
YES = [[(.7, 1), (2.4, .5), (2.4, 0)], [(4.1, 1), (2.4, .5)], [(6.4, .32), (8.4, .32)] + arc(7.4, .32, 1, .32, 0, 1.75, 12),
       [(10.6, .52), (9.8, .64), (9, .5), (10.6, .16), (9.8, 0), (8.9, .12)]]
NO = [[(6.8, 0), (6.8, 1), (9.8, 0), (9.8, 1)], arc(13.2, .34, 1.7, .34, 0, 2, 14)]
for m, lines in ((11.0625, YES), (11.3125, NO)): write(e, m, .125, lines)
# 34.625: the critical trace maps to keys 11-13. Keep the two-key TAP
# so the right edge stays aligned with its PJSK lane.
# 41-42 (a slide that jumps from side to side every 1/16, a trace over both at each jump) and 68 (the two
# long slides shake on their way): effects, kept as PJSK draws them. At 41-42 the trace flicks over
# both sides at each jump are a scrub, left and right, over keys that narrow.
e.clear(41, 42.01, ('FLK',))
for i in range(17):
    left = [0, 1, 3, 4, 5, 7, 8, 9, 9][i // 2]; w = max(5, round((16 - left) * .7))
    e.add('FLK', 41 + i/16, left if i % 2 == 0 else 16 - w, w, flick='L' if i % 2 == 0 else 'R')
# 54: five slides open one over the other from the middle to the whole field. A hand has the first;
# the heads of the others are hit left and right in turn.
for m, key, cell in ((54.125, 4, 3), (54.25, 9, 8), (54.375, 1, 0), (54.5, 13, 11)):
    e.drop(m, key)
    e.add('CHR', m, cell, 5)

# m11: YES and NO share the centre. Only the right-hand hold
# starts anew at 11.25; the middle starts on a trace under
# the fingers. Keep its beat as a relay between the drawings.
e.drop(11, 7)
e.drop(11.25, 7)
e.slide((11, 5, 6), (11.25, 5, 6), (11.5, 5, 6))

# 83: the left tap and the right release both send the hands
# rightwards at slightly different times.
e.flow(83, 83.125)

# 14.5: both hands sweep in off the tips. The two middle
# traces lead the motion by 12 ms. At 34.45 a separate
# three-trace brush runs the other way to the right wall.
for m, x, y in ((14.5+1/128, 3, 11), (14.5+1/64, 4, 9)):
    e.flick(m, x, 'R')
    e.flick(m, y, 'L')
e.flick(34+29/64, 11, 'R')

# 54: sustain the central slide release over the rest and land on the
# slide.
e.line(54.75, 0, 55, 7)
save(e, 227, 33)
