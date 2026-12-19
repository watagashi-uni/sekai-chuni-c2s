"""初音ミクの消失 MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides; its slides are swings and zigzags a hand follows (the
# crossing pairs at 87.25 and 95.25, the alternating C-curves at 19, 24, 83 and 91, the zigzag at 58),
# kept as they are, and every flick keeps its AIR (no hand lifts twice within 0.25 s). The 1/16 runs of
# full-width and single keys (96-111, 135) are as fast as PJSK's and two hands play them: nothing goes.
# 136-140.5: the last slide (6.7-9.3) flickers between 2 lanes and the whole field every 12 ticks while it
# narrows back, flicked up at the end: an effect, kept as PJSK draws it.
# m53.75: strike the centre at the rightmost reach of
# the joined wave. Keep the inner tap protected.
e.kind(53.75, 8, 'CHR')
save(e, 49, 35)
