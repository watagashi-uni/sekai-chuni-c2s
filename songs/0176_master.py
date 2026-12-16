"""マシンガンポエムドール MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides. The swinging slides (the S curves at 55-56.5, the zigzags
# with a note on each turn at 27-30) are moves a hand follows, kept as they are. What shakes is straightened:
# 14.625-15: a slide over 4-16 whose width flaps to the middle third and back every 1/32 while the left hand
# strikes 0-4: an effect. A HOLD over the keys it starts and ends on.
e.drop(14.625, 8); e.hold(14.625, 15, 4, 12)
# 106.5-106.75: a narrow slide that steps one key left and right every 0.09 s beside the big one the left
# hand holds: a shake. A HOLD over both places (12-16).
e.drop(106.5, 13); e.hold(106.5, 106.75, 12, 4)
# 112-112.5: the two halves (one a hand) shrink and grow every 1/32: held still at 0-8 and 8-16. Where
# they then sweep across each other to the far edges (112.5-112.75) stays: both hands meet in the
# middle and part, and either covers either slide.
for key in (2, 12):
    l = e.long(112, key); l.points = [q for q in l.points if not e.t(112) < q[0] < e.t(112.5)]
# 76.5: a full-width flick and another 1/8 later. The draft kept only the second (0.14 s apart), but they
# are two hands: the right one lifted at 76 and takes 76.5, the left one lifted at 76.25 and takes 76.625.
e.air(76.5, 8, 'AIR')
# 59.625-59.875 and 124.5-124.75: both sides flick up three times 1/8 apart: each hand keeps only its
# last AIR (draft).
save(e, 176, 36)
