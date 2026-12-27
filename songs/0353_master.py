"""キティ MASTER"""
from song import *
e = start()
# m9.9375-13. The centre ups switch hands as the outside taps
# move across. Start left in the first run, right in the second.
for m in (9.9375, 10.0625, 10.1875, 11.9375, 12.0625, 13):
    e.air(m, 7)

# m14 and 16. The two outside ups are 207 ms apart and use
# opposite hands. Keep the adjacent centre hits on the ground
# where that hand already has the outer up.
e.air(14.3125, 7, '')
e.air(15.9375, 7, '')

# m36. The new head just touches the six-bar diagonal in the
# source. Start on the two clear keys to its right, retaining
# the crossing at the next node and the full long diagonal.
l = e.long(36, 10)
l.points[0] = (l.tick, 10, 2, True)

# m42 and 50. One hand lifts on the gold hit while the other
# slides across to the same side and lifts at the tail.
# m44, 46, 48 and 52. Both hands are free for the broad
# pairs of opposing swipes. Use one hand for each direction.
for m, k, side in ((42, 12, 'AIR'), (44, 9, 'AUL'), (46, 4, 'AUL'),
                   (48, 9, 'AUL'), (50, 4, 'AIR'), (52, 7, 'AUR')):
    e.air(m+.625, k, side)

# m57.875. The narrow slide opens to full width at its up.
# Let that lift hang for a beat in the gap. Leave both
# staggered centre taps at 58.25 and 58.258 independent.
e.long(56.9375, 7).ex = True
e.line(57.875, 7, 58.125)

# 5: carry the left flick straight up to the next tap.
e.line(5, 0, 5.25, 0)
# 6 and 7: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((6.375, 0, 5), (7, 0, 5), (7.5, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 25, 26 and 29: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((25, 8, 9), (26, 8, 8), (29, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 41, 43 and 51: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x, y in ((41, 0, 0), (43.25, 12, 11), (43.75, 11, 11), (51.25, 0, 0), (51.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 45: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(45, 0, 45.25, 4)
# 59, 61 and 65: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((59.25, 11, 8), (61, 11, 8), (61.25, 0, 4), (65.5, 0, 0)):
    e.line(m, x, m+0.1875, y)
save(e, 353, 31)
