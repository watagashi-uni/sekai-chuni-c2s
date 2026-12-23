"""ストロボラスト MASTER"""
from song import *
e = start()
# 0-3: a pair on every second beat and nothing else, and the outer key
# on each bar is flicked up. That hand stays up and comes down on the
# inner key two beats later, which keeps its own short lift.
for m, x, y in ((0, 13, 8), (1, 13, 8), (2, 0, 5), (3, 0, 5)):
    e.line(m, x, m+.5, y)
# 19: the last lift of the same phrase, before the drums come in.
e.line(19.5, 3, 19.875, 0)
save(e, 305, 28)
