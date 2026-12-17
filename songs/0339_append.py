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
save(e, 339, 25)
