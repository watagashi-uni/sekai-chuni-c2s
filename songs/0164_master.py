"""Don't Fight The Music MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides. The slides that swing, zigzag or step with a note on each
# turn (8-9, 36-38, 56, 87-89, 107-109) and the wide ones with a notch where a critical key is struck
# at the edge (45, 49: the hands pass the slide between them) are moves the hands follow, kept as they
# are. The slides that shake (46, 46.375, 50, 50.375, 99.75, 102.25-103.5, 122.25-123) are effects: kept too.
# 39-39.333: the right hand flicks left off 11-16 at 39, the left hand flicks left off 6-11 at 39.167
# and off 0-5 at 39.333 (0.2 s). The draft counted 6-11 as the right hand's and kept the wrong ones:
# the left hand keeps its last, the right hand its only one.
e.air(39, 12, 'AUL'); e.air(39 + 1/6, 8, '')

# 51, 63 and 91: alternate the slide releases over the rests, starting
# on the left.
for m, x, y in ((51.75, 0, 0), (63.75, 8, 7), (91.25, 0, 0)):
    e.line(m, x, m+0.25, y)
# 83: open out from the paired flicks to the next chord.
e.line(83.5, 1, 83.75, 0)
e.line(83.5, 8, 83.75, 13)
save(e, 164, 36)
