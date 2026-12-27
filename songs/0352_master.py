"""命ばっかり MASTER"""
from song import *
e = start()
# 63.3125: the left hand is flicked to the left on four keys that grow,
# the right one taps beside each. 64.4375: the right hand is flicked
# out on five gold keys. 0.23 s apart each time, one hand for the
# flicks and one for the taps: bring back what the draft took out.
for m, x in ((63+5/16, 1), (63+7/16, 2), (63+9/16, 4)):
    e.air(m, x, 'AUL')
for i in range(4):
    e.air(64+7/16+i/8, 14, 'AUR')

# 24 and 26: one gold key in the middle is flicked up, the next note is
# the same key again. Up over the rest and straight down.
e.line(24+3/16, 6, 24+7/16, 6)
e.line(26+3/16, 8, 26+7/16, 8)
# 31.25: a full-width double flick before three empty beats. Both hands
# stay up and land on the pair that opens 32.
e.line(31.25, 1, 32, 1)
e.line(31.25, 12, 32, 12)

# 8-12 and 65: sustain the flicks over the offbeats on the other side.
# Land on the next hit for that hand.
for m, x, y in ((8.625, 0, 3), (9.625, 13, 13), (12.625, 13, 11), (65, 0, 4)):
    e.line(m, x, m+0.125, y)
# 24: carry the left flick inwards to the next tap.
e.line(24.6875, 5, 24.9375, 7)
# 35: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(35.875, 0, 36.125, 0)
# 44: hold both slide releases up to the next chord.
for m, x, y in ((44.125, 0, 0), (44.125, 12, 12), (44.625, 4, 3), (44.625, 8, 9)):
    e.line(m, x, m+0.125, y)
# 45: hold both slide releases up to the next chord.
e.line(45.125, 0, 45.25, 5)
e.line(45.125, 12, 45.25, 12)
# 51: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(51.4375, 0, 51.625, 5)
# 65: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(65.75, 8, 65.875, 12)
save(e, 352, 28)
