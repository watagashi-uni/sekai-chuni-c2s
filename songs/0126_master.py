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

# 8: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(8.125, 0, 8.25, 0)
e.line(8.125, 12, 8.25)
# 14: hold both slide releases up to the next chord.
e.line(14.625, 0, 14.875, 0)
e.line(14.625, 8, 14.875, 12)
# 21: carry the left flick straight up to the next tap.
e.line(21.625, 0, 21.8125, 0)
# 22: carry the right flick straight up to the next tap.
e.line(22.625, 12, 22.875, 12)
# 43: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((43.4375, 8, 8), (43.6875, 0, 4)):
    e.line(m, x, m+0.1875, y)
save(e, 126, 30)
