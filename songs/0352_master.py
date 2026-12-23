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
save(e, 352, 28)
