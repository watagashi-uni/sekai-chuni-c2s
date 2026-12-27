"""カゲロウデイズ MASTER"""
from song import *
e = start()
# m1.25. Keep both zigzags and their simultaneous left flicks.
# m60.25. Each diagonal has its own head as the hands switch.
# m78. The two looping curves cross and return to the edges.
# Keep the following narrow pairs and short holds separate.

# 7: carry the left flick straight up to the next tap.
e.line(7.5, 0, 8, 0)
# 16, 54, 55 and 94: open out from the paired lifts to the next chord.
for m, x, y in ((16, 4, 0), (16, 8, 11), (54.75, 0, 0), (54.75, 8, 12), (55.75, 4, 0), (55.75, 8, 12),
                (94.75, 0, 0), (94.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 43 and 46: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((43, 12), (43.25, 0), (43.5, 12), (46.25, 0)):
    e.line(m, x, m+0.25, x)
# 83-86: alternate the flicks, starting on the left. Leave the offbeats
# to the opposite hand.
for m, x, y in ((83, 0, 0), (83.25, 12, 12), (83.5, 0, 0), (84.25, 8, 12), (85.25, 0, 0),
                (86.25, 8, 8)):
    e.line(m, x, m+0.25, y)
# 110 and 112: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((110, 12, 12), (112, 12, 8)):
    e.line(m, x, m+0.25, y)
save(e, 171, 31)
