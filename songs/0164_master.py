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
save(e, 164, 36)
