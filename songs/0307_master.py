"""おこちゃま戦争 MASTER"""
from song import *
e = start()
# m1.625. The outside hand would repeat after 171 ms.
# Keep its last up and the inner up by the free hand.
e.air(1.6875, 9)

# m48.5. Left lifts in the centre before right repeats on
# the outside. At m64.625 right finishes the shorter of the
# two parallel slides, leaving the other lift to left.
e.air(48.5, 7)
e.long(64.375, 13).air = 'AIR'

# m80. Four widening flicks alternate hands, like m101.375.
# Keep their widths, with 343 ms between lifts per hand.
for i, side in enumerate('LRL'):
    e.air(80+i/8, 7, 'AU'+side)

# m94.375. Right takes both single ups, left takes the lift
# in the double. Keep both ground hits. At m97.75 right has
# both consecutive right flicks, so lift on the latter only.
e.air(94.375, 6)

# m12-14 and 86.5. Keep the moving cutouts and every step
# of the little paired shakes, with the two ups at 86.75.

# 0: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(0.75, 13, 1.25, 8)
# 1, 5 and 7: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((1.75, 13, 8), (5.25, 12, 12), (5.75, 12, 12), (7.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 7: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(7.75, 0, 8, 3)
e.line(7.75, 12, 8)
# 17: open out from the paired flicks to the next chord.
e.line(17.75, 4, 18, 0)
e.line(17.75, 8, 18, 12)
# 22: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(22.875, 11, 23.125, 8)
# 26: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(26.25, 12, 26.5, 12)
# 53 and 55: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((53.25, 4, 0), (53.75, 0, 0), (55.25, 8, 12)):
    e.line(m, x, m+0.25, y)
save(e, 307, 31)
