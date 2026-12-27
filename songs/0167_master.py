"""オルターエゴ MASTER"""
from song import *
e = start()
# m22 and 30. The long scalloped slide leaves the other
# hand free for the alternating flicks. Keep every lobe.
# m62-63. Each tapered strip ends on an up as its opposite
# starts. At 65.333 the three lifts go right, left, right.
# m94-95. The circle and two following pairs all have heads.
# m97.375. Right takes the full hit after the left-half lift.

# 17, 51 and 82: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((17.5, 0, 0), (51.125, 12, 8), (82, 0, 0)):
    e.line(m, x, m+0.25, y)
# 51: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(51.375, 4, 51.625, 4)
# 55 and 103: hold both lifts up to the next chord.
for m, x, y in ((55.5, 0, 0), (55.5, 12, 12), (103.5, 0, 0), (103.5, 8, 12)):
    e.line(m, x, m+0.5, y)
# 62 and 63: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((62, 0, 4), (62.25, 12, 8), (62.75, 7, 11), (63, 0, 4), (63.25, 12, 8), (63.75, 7, 12)):
    e.line(m, x, m+0.25, y)
# 80: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(80, 0, 80.25, 0)
e.line(80, 12, 80.25)
# 81: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(81.375, 0, 81.625, 3)
save(e, 167, 31)
