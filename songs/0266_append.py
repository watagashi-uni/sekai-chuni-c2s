"""YY APPEND"""
from song import *
e = start()
# 4.5-5: a slide that crosses over a hold beside it: one hand holds both, as PJSK.
# 9.625-9.75: two critical slides, one jumping to and fro: an effect, kept as PJSK draws it.
# 32.625-33, 56.625-57: critical taps with crossing critical slides (no heads of their own in PJSK)
# growing out of them: each hand strikes its pair of taps, the slide heads under them with them.
# The first branch straddles two distinct taps. Keep both taps and give the covered slide an ExTAP
# head so the palm can land anywhere across the pair without an early ATTACK.
for m, key in ((32.625, 2), (32.75, 9), (56.625, 9), (56.75, 2)):
    e.long(m, key).ex = True
# 33-33.25, 57-57.25: two plain TAPs, each with a guide across the field a 1/8 long and a trace on it
# every 1/32 to its end; the second ends in a flick to the side. The draft makes AIR lines of them,
# but each hand starts on a plain tap and is carried along the floor over the traces, not lifted: one
# SLIDE along each guide, ending on its last trace, the second lifting off sideways (as 0127 26.25).
for m, (a, b), (c, d), air in ((33, (0, 11), (1, 12), 'AUR'), (57, (12, 1), (11, 0), 'AUL')):
    e.c.lines = [l for l in e.c.lines if l.points[0][0] not in (e.t(m), e.t(m + 1/8))]
    e.cut(m, a + 1); e.cut(m + 1/8, b + 1); e.cut(m + 1/8, c + 1); e.cut(m + 1/4, d + 1)
    e.slide((m, a, 4), (m + 1/8, b, 4))
    e.slide((m + 1/8, c, 4), (m + 1/4, d, 4), air=air)

# 28-30 and 52-54: sustain the slide releases over the offbeats on the
# other side. Land on the next tap for that hand.
for m, x, y in ((28.75, 4, 0), (30.75, 8, 12), (52.75, 9, 11), (54.75, 3, 0)):
    e.line(m, x, m+0.25, y)
# 31 and 55: alternate the flicks over the rests, starting on the left.
for m, x, y in ((31.4375, 4, 8), (55.4375, 8, 5)):
    e.line(m, x, m+0.125, y)
# 45 and 46: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((45, 0, 0), (45, 11, None), (46, 4, None), (46, 9, 12)):
    e.line(m, x, m+0.25, y)
# 65 and 67: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((65, 0, None), (65, 13, 8), (67, 0, 5), (67, 13, None)):
    e.line(m, x, m+0.125, y)
# 71: carry both slide releases to the right in parallel across the
# rest.
e.line(71, 0, 71.125, 3)
e.line(71, 8, 71.125, 11)
save(e, 266, 29)
