"""初音ミクの消失 MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces and no guides; its slides are swings and zigzags a hand follows (the
# crossing pairs at 87.25 and 95.25, the alternating C-curves at 19, 24, 83 and 91, the zigzag at 58),
# kept as they are, and every flick keeps its AIR (no hand lifts twice within 0.25 s). The 1/16 runs of
# full-width and single keys (96-111, 135) are as fast as PJSK's and two hands play them: nothing goes.
# 136-140.5: the last slide (6.7-9.3) flickers between 2 lanes and the whole field every 12 ticks while it
# narrows back, flicked up at the end: an effect, kept as PJSK draws it.

# 21 and 23: bring each raised hand back on its next hit after the gap.
for m, x, y in ((21.125, 0, 0), (21.75, 12, 12), (23.125, 12, 8), (23.75, 0, 1)):
    e.line(m, x, m+0.25, y)
# 28: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(28, 8, 28.25, 8)
# 28: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(28.25, 4, 28.5, 4)
# 70: the paired hold releases lead to a single wide hit. Keep both
# hands up to that beat.
e.line(70.5, 0, 71)
e.line(70.5, 8, 71, 8)
# 84 and 92: hold both lifts up to the next chord.
for m in (84, 92):
    e.line(m, 0, m+0.25, 1)
    e.line(m, 11, m+0.25, 9)
# 112 and 113: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((112, 12, 8), (112.5, 4, 0), (113, 8, 8)):
    e.line(m, x, m+0.25, y)
# 116 and 117: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((116.25, 8), (116.75, 4), (117.25, 8)):
    e.line(m, x, m+0.25, x)
save(e, 49, 35)
