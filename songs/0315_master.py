"""What's up? Pop! MASTER"""
from song import *
e = start()
# The draft is kept as it is: PJSK's MASTER has no traces, no guides and no decoration, and nothing in it
# needs a third hand. What check.py points at is the original's play:
# 20, 28: a wide slide that sweeps across the field while the other hand strikes keys over it, the
#   last of them (20.375, 28.375) on the side the slide has just left. In PJSK as here the hands
#   trade places; a SLIDE is held by any touch, so the striking hand can take it over instead.
# 85, 86: a hand holds the slide at the edge and starts a second one beside it. PJSK's 2-lane notes
#   are 3 keys here, so the new head lies one key into the held slide: the same hand, nothing to protect.
# 31, 128 likewise: two slides side by side, or four that meet in the middle and part at the end,
#   held by the hands that are already there; each hand lifts off its half at 128.875.
save(e, 315, 37)
