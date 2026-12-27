"""ゴーストルール MASTER"""
from song import *
e = start()
# 4-7: preserve the repeated lateral jumps. The hand on the outside
# is free for the accents between them.
# 98, 102, 106 and 110: the quarter-length slides widen and step in
# or out of the centre. Each lift belongs to the hand leaving its end.
# At 99.5, 103.5, 107.5 and 111.5 the next lift is on the other side.

# 4-7: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x in ((4.25, 0), (4.75, 0), (5.25, 0), (6.25, 12), (6.75, 12), (7.25, 12)):
    e.line(m, x, m+0.25, x)
# 14 and 18: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((14, 12), (18, 0)):
    e.line(m, x, m+0.25, x)
# 15: keep both hands up from the flicks to the next pair of hits.
e.line(15.75, 0, 16, 0)
e.line(15.75, 12, 16, 12)
# 20, 21 and 26: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((20.25, 12, 8), (21.25, 0, 4), (26.25, 8, 12), (26.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 38 and 42: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((38.25, 0, 0), (42.25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 83 and 87: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((83, 8, 11), (83.375, 4, 0), (87, 4, 3), (87.375, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 199, 33)
