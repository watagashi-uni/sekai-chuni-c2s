"""シネマ MASTER"""
from song import *

e = start()
# m12 and 31: the right-hand lifts are 242 ms apart. Restore
# every other one going back from the final accent, keeping the
# left taps and the four short holds at m19-20 intact.
e.air(12 + 7/16, 12, 'AUR')
e.air(31 + 7/16, 8, 'AIR')
# m45 and 49: the three centre swipes alternate hands. Lift
# left then right after the first tap, and mirror the response.
e.air(45.875, 6, 'AUL')
e.air(49.875, 10, 'AUR')
save(e, 126, 30)
