"""ダンスロボットダンス MASTER"""
from song import *

e = start()
# m46: four distinct pieces of the zigzag. At m50
# the four strokes change hands with a gap across the floor.
# m60-66: keep the expanding blocks and alternating releases.

# 23, 37 and 38: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((23.5, 4, 0), (23.5, 12, 8), (37, 4, 0), (37, 8, 12), (38, 4, 0), (38, 8, 12)):
    e.line(m, x, m+0.25, y)
# 35: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(35.5, 4, 8, 35.75, 0)
# 42: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(42.5, 0, 42.75)
e.line(42.5, 8, 42.75, 8)
# 60 and 62: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((60, 9), (62, 1)):
    e.line(m, x, m+0.25, x)
# 60, 62 and 66: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x, y in ((60.25, 3, 3), (60.5, 9, 9), (60.75, 3, 0), (62.25, 9, 9), (62.5, 1, 1),
                (62.75, 9, 12), (66.25, 9, 9), (66.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 66: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(66.75, 9, 67, 11)
save(e, 68, 30)
