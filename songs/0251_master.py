"""フロイライン＝ビブリォチカ MASTER"""
from song import *
e = start()
# m3.625 and 45.875. One hand has the widening strip while
# the other flicks three times. Lift on one and three, 324 ms
# apart. Both hands lift on the third hit.
e.air(3.625, 9, 'AUR')
e.air(45.875, 6, 'AUL')

# m47.875 and 49.875. The same rhythm now has two taps in
# the gaps. Mirror the first and last lifts, leaving the
# middle flick down so the other hand can play both taps.
e.air(47.875, 13, 'AUR')
e.air(49.875, 2, 'AUL')
e.air(50, 4, '')

# m97.25. Keep the middle double on the ground for the paired
# lift 162 ms later. Keep the waves through the long closing
# braid from 102.708 to the outward release.
save(e, 251, 31)
