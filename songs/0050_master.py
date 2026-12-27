"""Blessing MASTER"""
from song import *
e = start()

# m40: Keep the source lifts on the original hits and releases.
e.air(40, 12, 'AIR')
e.air(40.0625, 7, 'AIR')

# m6.4375: carry the lifts across the gap to the next keys.
e.kind(6.4375, 12, 'CHR')
e.line(6.4375, 12, 6.75, 7)
e.kind(8.4375, 4, 'CHR')
e.line(8.4375, 4, 8.6875, 3)

# 5: alternate the flicks over the rests, starting on the left.
for m, x, y in ((5.375, 3, 0), (5.875, 9, 12)):
    e.line(m, x, m+0.125, y)
# 13: keep the right hand up from the slide release to the next tap
# while the left takes the two taps.
e.line(13.6875, 12, 13.9375, 8)
# 15: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(15.6875, 0, 15.9375, 4)
# 17 and 19: keep both hands up from the flicks to the next pair of
# hits.
for m in (17.6875, 19.6875):
    e.line(m, 4, m+0.125, 4)
    e.line(m, 8, m+0.125, 8)
# 26, 30 and 40: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((26.5, 0, 4), (26.75, 12, 8), (30.5, 12, 8), (30.75, 0, 4), (40.3125, 1, 0)):
    e.line(m, x, m+0.125, y)
# 29: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(29.875, 12, 30.125, 12)
# 45: keep the right hand up from the slide release to the next tap
# while the left takes the two taps.
e.line(45.3125, 13, 45.625, 11)

# 13.625 and 15.625: release the leading arc outwards. That hand comes
# back for the gold key while the other rises on the longer arc.
e.air(13.625, 7, 'AUL')
e.air(15.625, 5, 'AUR')
save(e, 50, 27)
