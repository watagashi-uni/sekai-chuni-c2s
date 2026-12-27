"""リンちゃんなう！ MASTER"""
from song import *

e = start()
# m9-16: keep the short zigzags with their own inner taps.
# m68-75: the groups of three short holds alternate lanes while
# the other hand plays the gold notes. Each head is a strike.
# m110-117: the diagonal ends before the two outward lifts.
# Keep both lifts and change sides with the original pattern.

# 35, 37, 94 and 100: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((35.25, 4, 0), (37.25, 8, 12), (94.75, 11, 8), (100.75, 12, 12)):
    e.line(m, x, m+0.25, y)
# 38: bring both hands in from the outer slide releases to the narrower
# chord.
e.line(38.75, 0, 39, 4)
e.line(38.75, 12, 39, 8)
# 94-99: bring each raised hand back on its next tap after the gap.
for m, x in ((94, 11), (94.25, 0), (96, 0), (96.25, 11), (98, 12), (99, 0)):
    e.line(m, x, m+0.25, x)
# 95-97 and 103-107: sustain the flicks over the long notes on the
# other side. Land on the next hit for that hand.
for m, x in ((95.5, 11), (97, 11), (97.5, 0), (103.75, 0), (107.75, 12)):
    e.line(m, x, m+0.25, x)
# 117: carry the paired flicks over the gap to the two new heads.
e.line(117.75, 0, 118, 0)
e.line(117.75, 8, 118, 8)
save(e, 303, 30)
