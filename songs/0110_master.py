"""千本桜 MASTER"""
from song import *
e = start()
# m44.5. Both arms of the X keep their full pattern of widening
# and shrinking, with the right flick on the far end.

# m68.5. Eight gold taps alternate left and right. A lift every
# second tap would give the same hand only 0.195 s. Use both outer
# pairs, keeping all four taps between them. The next full tap at
# 69 stays down so that both hands lift at 69.125.
e.air(68.5, 4, 'AUL')
e.air(68.5625, 11, 'AUR')
e.air(68.9375, 14, 'AUR')

# m74. The two double flicks are likewise only 0.195 s apart.
# Both hands still strike twice, lifting on the second chord.

# 57: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(57, 0, 57.1875, 0)
# 66: sustain the central flick over the rest and land on the tap.
e.line(66.5, 5, 66.75, 8)
save(e, 110, 32)
