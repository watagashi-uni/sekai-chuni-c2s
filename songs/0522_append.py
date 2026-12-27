"""WAVE APPEND"""
from song import *
e = start()
# 1-4, 13-17, 37, 41-44: waves of slides swinging from side to side: kept as PJSK draws them.
# 11.5-12: two holds under a full-width trace while the scroll slows down: the trace is their visible step
# (draft). 12.0156, 12.2656: tiny chevrons of unjudged slides, 12 ticks long, at the normal speed: too short
# to be seen, not drawn.
# 17.25, 17.75, 37.25, 37.75: a tap of the other hand over the edge of the swinging slide: PJSK's own
# (check.py's notes on a long note).
# 18.75, 38.75: guides that carry a slide's end and a short hold on for 1/16 after them: a line behind a
# note (the draft's trails), not drawn.
e.c.crushes = [z for z in e.c.crushes if not (e.t(18.7) <= z.tick < e.t(18.8) or e.t(38.7) <= z.tick < e.t(38.8))]
# 27, 49 (and 27.5, 49.5): a tap flicked right whose guide winds over the field to the critical trace that
# sweeps right a quarter later: an AIR line along the guide, landing there (draft).
# 28, 48: both hands part from the middle out to the edges and their guides cross back to the middle:
# two AIR lines, both landing on the middle trace (draft). 48.25-48.75: the middle trace is flicked up in
# PJSK, but the hands land on it and part again 0.014 s later: no AIR there.
# 29-31: the scroll all but stops on each beat. 30.875: the critical trace on the unjudged end of the hold
# at 0-5 is that end, not a CHR to strike as the hand lets go.
e.cut(30.875, 1)
# 51.1875, 55.1875: a tap of 4-12 flicked left between the other hand's notes at 51.125 and 51.25: the
# left hand's (it plays 51 and 51.3125 too), so its AIR stays; the draft took it for the right hand's,
# which goes up at 51.25.
for m in (51.1875, 55.1875): e.air(m, 8, 'AUL')
# 53, 53.25: two shaking slides on the same keys, each side of 0-8 and then 8-16: an effect, kept as PJSK
# draws it. Their ends are unjudged and a critical trace lies on the same keys there (53.125 0-4,
# 53.375 12-16): that is the end, not a CHR to strike as the hand lets go.
e.cut(53.125, 1); e.cut(53.375, 13)
# 60-61: the last slide shrinks to the middle, flashes to full width every 1/128 (an effect, kept) and the
# guides over it draw a roof while the scroll leaps: drawn as trails (draft).

# 1-4: each wave releases one hand as the other swings through.
# Link each release back to its next arc. The last one in each
# group comes down on a tap before the following run.
for m, x in ((1.5, 8), (1.75, 4), (2.5, 4), (3.5, 4), (3.75, 8), (4.5, 8)):
    e.line(m, x, m+.25, x)
save(e, 522, 30)
