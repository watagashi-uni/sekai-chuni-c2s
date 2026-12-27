"""glow APPEND"""
from song import *
e = start()
# 11.5: the zero-length hold supplies the only hit for both headless
# arcs. Strike the left one and catch the gold right head in the same touch.
e.cut(11.5, 8)
right, = [l for l in e.c.longs if l.tick == e.t(11.5) and l.points[-1][1] == 11]
right.ex = True

# 30.625 and 43.625-43.875: keep the original strikes over the curves.
# 36.125: the four releases lift in adjacent pairs, one pair per hand.
# 39.75: the critical tap is already the gold head of the short hold.
e.cut(39.75, 1)

# 11: keep both hands up from the slide releases to the next pair of
# hits.
e.line(11.75, 0, 12, 5)
e.line(11.75, 11, 12, 11)
# 20 and 22: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((20, 0, 4), (22, 12, 8)):
    e.line(m, x, m+0.125, y)
# 20, 22 and 24: sustain the flicks over the offbeats on the other
# side. Land on the next slide for that hand.
for m, x, y in ((20.25, 9, 7), (20.75, 11, 8), (22.25, 3, 4), (24.25, 9, 7)):
    e.line(m, x, m+0.25, y)
# 22: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(22.75, 1, 23, 3)
# 24: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(24.75, 11, 24.875, 8)
# 32: hold both slide releases up to the next chord.
e.line(32.125, 0, 32.25, 0)
e.line(32.125, 9, 32.25, 9)
save(e, 339, 25)
