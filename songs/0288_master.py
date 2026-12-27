"""アンハッピーリフレイン MASTER"""
from song import *
e = start()
# m0.875 and 2.875. The outside holds swap sides as the
# other hand finishes its row of small taps.
# m52.25. Both S curves finish with right flicks. Keep them
# together and preserve all four changes of hand at m60-63.
# m65 and 73. The tail lift and the next outer flick are
# 146 ms apart but belong to opposite hands.

# 23, 39, 69, 77, 97 and 101: alternate the flicks, starting on the
# left. Leave the offbeats to the opposite hand.
for m, x, y in ((23, 0, 0), (39, 12, 12), (69.625, 0, 4), (77.625, 12, 8), (97.625, 0, 0),
                (101.625, 12, 12)):
    e.line(m, x, m+0.25, y)
# 49-54: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((49, 12, 8), (49.375, 0, 0), (50, 0, 0), (53, 0, 0), (53.375, 12, 8), (54, 12, 8)):
    e.line(m, x, m+0.375, y)
# 50 and 54: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((50.375, 12, 11), (54.375, 0, 4)):
    e.line(m, x, m+0.375, y)
# 65, 73 and 98: alternate the slide releases, starting on the left.
# Leave the offbeats to the opposite hand.
for m, x in ((65.625, 0), (73.625, 12), (98.5, 0)):
    e.line(m, x, m+0.25, x)
# 70 and 78: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((70.5, 12), (78.5, 0)):
    e.line(m, x, m+0.25, x)
save(e, 288, 31)
