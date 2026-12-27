"""あの夏が飽和する。 MASTER"""
from song import *
e = start()
# m7.75: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m8: the guide ends on a flick. Lift from the strip.
e.long(8, 12, end=True).air = 'AUR'

# m32.125: Keep the source lifts on the original hits and releases.
e.air(32.125, 4, 'AUL')
e.air(33.125, 5, 'AUR')

# m5.25: carry the lifts across the gap to the next keys.
e.kind(5.25, 3, 'CHR')
e.line(5.25, 3, 5.375, 7)
e.kind(5.75, 0, 'CHR')
e.line(5.75, 0, 5.875, 3)
e.kind(6.25, 9, 'CHR')
e.line(6.25, 9, 6.375, 5)
e.kind(7.25, 3, 'CHR')
e.line(7.25, 3, 7.375, 7)

# 6 and 18: carry the right-hand flicks to the next taps while the left
# hand takes the offbeats.
for m, x, y in ((6.75, 12, 9), (18.75, 8, 8)):
    e.line(m, x, m+0.125, y)
# 7 and 14: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((7.625, 0, 0), (14.5, 12, 9)):
    e.line(m, x, m+0.125, y)
# 15: keep the right hand up from the hold release to the next tap
# while the left follows the long note.
e.line(15, 12, 15+5/24, 9)
# 22: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(22, 8, 22+5/24, 12)
# 23: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(23, 9, 23+5/24, 12)
# 23: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(23.5, 3, 23.625, 0)
# 31: hold both flicks up to the next chord.
for m, x, y in ((31, 0, 0), (31, 9, 11), (31.25, 0, 4), (31.25, 9, 9), (31.5, 0, 0), (31.5, 9, 12)):
    e.line(m, x, m+0.125, y)

# 19: answer the earlier right stroke with the four-tick guide
# off the centre tap. The other hand takes the right lift.
e.add('FLK', 19 + 324/384, 1, 6, flick='L')

# 35.375: both gold hits sweep in along the two guides. Meet at the
# middle trace. Carry just one strip beyond it to keep the single
# original release.
m = 35.375
e.lead_in(m, 0, 8, 5, side='L')
e.carry(m, 11, (m+4/384, 8, 5), (m+8/384, 8, 3))
save(e, 650, 28)
