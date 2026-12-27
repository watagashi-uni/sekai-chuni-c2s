"""アイデンティティ MASTER"""
from song import *
e = start()
# m49-54. Keep both interlocking strips, including the
# short hold under the curve at 53 and the two lifts at 54.875.
# m56 and 60. Give the long arc to one hand and keep the
# other hand's taps and short holds separate.
# m105 and 109. Keep the centre accents by the moving edge.
# m120. The final four bars taper continuously to one edge.

# 23 and 87: alternate the flicks over the rests, starting on the left.
for m, x, y in ((23.25, 0, 0), (87.25, 11, 13)):
    e.line(m, x, m+0.25, y)
# 24, 32, 69 and 77: hold both lifts up to the next chord.
for m, x, y in ((24.25, 0, 0), (24.25, 9, 7), (32.25, 0, 5), (32.25, 9, 12), (69.75, 4, 0),
                (69.75, 8, 13), (77.75, 4, 0), (77.75, 8, 13)):
    e.line(m, x, m+0.25, y)
# 40 and 44: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((40, 12, 8), (44, 0, 4)):
    e.line(m, x, m+0.25, y)
# 54: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(54.875, 3, 55.125)
e.line(54.875, 8, 55.125, 9)
save(e, 231, 31)
