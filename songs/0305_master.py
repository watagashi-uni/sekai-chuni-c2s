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

# 5-17: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((5, 13, 8), (7, 0, 5), (9, 8, 11), (13, 3, 5), (15, 11, 8), (17, 5, 3)):
    e.line(m, x, m+0.25, y)
# 35 and 39: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((35.5, 0, 4), (35.5, 12, None), (39.5, 0, None), (39.5, 12, 8)):
    e.line(m, x, m+0.125, y)
# 41 and 45: hold both slide releases up to the next chord.
for m in (41.5, 45.5):
    e.line(m, 0, m+0.125, 0)
    e.line(m, 11, m+0.125, 11)
# 42 and 46: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((42, 11), (46, 0)):
    e.line(m, x, m+0.125, x)
save(e, 305, 28)
