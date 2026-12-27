"""チルドレンレコード MASTER"""
from song import *
e = start()
# m8-14. The zigzags exchange sides on fresh heads. Leave the
# taps between them on the free hand's side.
# m22. Right then left lift in succession as right starts the
# broad turn. Keep the entire bend at 43.875 over the next bars.
# m94.875 and 95.375. The right arc can brush the centre
# just before the new head. Both centre starts are already gold.

# 23-36: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((23.875, 0, 4), (24.875, 12, 8), (27.875, 12, 8), (28.875, 0, 4), (32.25, 0, 4),
                (36.25, 12, 8)):
    e.line(m, x, m+0.25, y)
# 33, 37, 64, 66 and 93: sustain the flicks over the ground notes on
# the other side. Land on the next hit for that hand.
for m, x, y in ((33.25, 0, 4), (37.25, 12, 8), (64, 0, 0), (64.25, 8, 12), (66.25, 8, 12),
                (93.125, 11, 11)):
    e.line(m, x, m+0.25, y)
# 55: the paired flicks lead to a single wide hit. Keep both hands up
# to that beat.
e.land_pair(55.5, 0, 11, 55.75, 0)
# 68 and 69: alternate the slide releases, starting on the right. Leave
# the ground notes to the opposite hand.
for m, x, y in ((68.875, 12, 8), (69.125, 0, 4), (69.375, 12, 8)):
    e.line(m, x, m+0.25, y)
# 69: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(69.875, 12, 70.25, 13)
save(e, 136, 32)
