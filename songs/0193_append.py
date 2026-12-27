"""ワールドワイドワンダー APPEND"""
from song import *
e = start()
# 2.125-2.25, 10.625-11, 11.375-11.5, 13.375-13.5, 48.625-48.875: one hand flicks again and again 1/8
# (0.211 s) apart on its own side while the other hand plays on: only that hand's last flick lifts, the
# rest are struck on the floor (draft thin_airs(), the AIR_GAP rule).
# 14-14.875: a HOLD with a slide beside it that runs onto it and ends unjudged, the pair struck as one
# 8-key head and stepped across: as PJSK draws them (the slide ends 6 ticks before the HOLD).
# 20.75-21.25: four slides that close into the middle over a trace and open again: as PJSK draws them.
# The two right ends both flick right, lifted together with the hand that holds them.
# 22.75-23: the left slide sweeps across to the right side into the right hand's two holds while the
# left hand comes back for the critical tap on 0-5, and the right hand keeps it to 25: PJSK's own.
# 37.375-37.625: a critical slide sweeps from the right side to the left, past the left hand's lift:
# the hands hand it over on the way (hands.py finds a way).

# 30 and 38: alternate the flicks over the rests, starting on the
# right.
for m, x in ((30.5, 11), (38.5, 0)):
    e.line(m, x, m+0.25, x)
save(e, 193, 29)
