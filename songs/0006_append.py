"""ヒバナ -Reloaded- APPEND"""
from song import *
e = start()
# 24.6-26: one hand holds the middle slide while the other's slide swings across it and back: kept
# as PJSK draws it; the swinging one passes over the held hand.
# 45.75-47.75, 49.75-51.75: a slide curving in from one side every 1/4, ending in a sideways flick with
# two traces flicked on outwards 1/64 apart, the hands taking turns: AIR on each end and the traces as
# FLKs (draft; docs/charting.md section 8, a few loose traces after a flick). hands.py calls the
# second trace tight (3 keys in 0.019 s): it is one swipe outwards, as in PJSK.
# 22.25-23.4: two slides with heads side by side that open into one place and are held together:
# kept, one hand holds both.

# 11: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x in ((11, 8), (11.25, 4), (11.5, 8)):
    e.line(m, x, m+0.25, x)

# 75.875: the two critical holds start together just past the
# rightward stroke. Keep both pickups gold at the slowdown.
for x in (4, 8): e.long(75.875, x).ex = True
save(e, 6, 33)
