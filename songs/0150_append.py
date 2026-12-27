"""トキヲ・ファンカ APPEND"""
from song import *
e = start()
# 9-11: two slides from the edges that meet in the middle under the slowed scroll: as PJSK draws them
# (the left one ends 2 ticks early so the two ends stay apart, draft).
# 27-31: one hand holds a pair of wobbling slides (two keys of four each, swapping places) while the other
# strikes beside them: PJSK's own; the wobble is an effect.
# 30.5-31: a trace every 1/32 (0.0625 s, just slower than a dense sweep) waving over 0-11 while the other
# hand holds the right-hand slides: FLKs as PJSK spaces them, the hand rubs along the wave. The turn at
# 30.656 lies on the right slide and is its node (draft).
# 31-31.36: the right slide's jagged edge every 1/64: an effect, kept.
# 32-32.75: pairs of short HOLDs, a hand each in turn, with a full-width tap between for the other hand:
# PJSK's own (check.py's notes on long notes).

# 2, 3 and 4: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((2.875, 8), (3.875, 4), (4.875, 8)):
    e.line(m, x, m+0.25, x)
# 38, 47 and 49: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((38.875, 8, 12), (47.875, 12, 8), (49.875, 0, 4)):
    e.line(m, x, m+0.125, y)

# 30.5: the first right turn is a step on the held strip. Point the
# free hand back left after it and turn again at each end of the
# smaller wave.
e.flicks(30.5, 1/32, 'RRRRR')
e.flicks(30.6875, 1/32, 'LLLLLRRRLLL')
save(e, 150, 29)
