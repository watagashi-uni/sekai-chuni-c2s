"""ワールドイズマイン MASTER"""
from song import *
e = start()
# 5 and 7: the outer tip lifts lead into the next chords.
# Ride back towards the middle while the other hand stays free.
for m, key, end, landing in ((5, 13, 5.5, 8), (7.5, 1, 7.875, 5)):
    e.line(m, key, end, landing)

# 32: both upswipes travel left together across the half-bar rest.
e.kind(32, 5, 'CHR')
e.kind(32, 12, 'CHR')
e.long(32.5, 5).ex = True
e.line(32, 6, 32.5, 1)
e.line(32, 13, 32.5, 6)

# 53 and 91: two parallel arcs release separately, one per hand.
e.long(53, 1).air = 'AIR'
e.long(91, 13).air = 'AIR'

# 63: keep the centre up until the full-width landing.
e.kind(63, 7, 'CHR')
e.line(63, 7, 63.375, 7)

# 24 and 53: carry the right slide releases across the gaps to the next
# taps.
for m, x, y in ((24.625, 7, 5), (53.5, 12, 9)):
    e.line(m, x, m+0.25, y)
# 36: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(36.25, 12, 36.5, 13)
# 51: carry the left slide release straight up to the next tap.
e.line(51.5, 0, 51.875, 0)
# 81: carry the right flick straight up to the next tap.
e.line(81.875, 12, 82.125, 12)
save(e, 48, 29)
