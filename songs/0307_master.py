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
save(e, 307, 31)
