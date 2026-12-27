"""ECHO APPEND"""
from song import *
e = start()
# 7: four full-width holds with glitching marks on them ("I D K"), drawn in black (draft), lifted at the end.
# 7.08-7.3: the headless, endless long notes of the glitch are those marks, not notes to play.
# 18.625-19.5: four slides close into the middle at 19; the inner two end there (unjudged) and two
# critical slides start in the middle, under the outer two passing through. The hands come in on the
# outer ones and are on those keys before the heads' time: ExTAPs.
for key in (6, 9):
    for l in [l for l in e.c.longs if l.tick == e.t(19) and l.points[0][1] <= key < sum(l.points[0][1:3])]: l.ex = True
# 32-32.25: the two slides shake at 10000x scroll (an effect, as PJSK draws it), then hold the sides to 35.75.
# 36, 37, 38, 38.5, 40, 41, 42, 42.5: a critical TAP on a long note whose head PJSK does not judge: the
# TAP is its head (ExTAP), not a CHR on top of it.
for m, key in ((36, 13), (37, 1), (38, 13), (38.5, 1), (40, 9), (41, 5), (42, 9), (42.5, 5)):
    e.cut(m, key); e.long(m, key).ex = True
# m41/42: the diagonals now run through the middle. Give
# the free hand the two outer keys of each real strike.
for m, x in [(41, 4), (42, 10), (42.5, 4)]:
    e.add('CHR', m, x, 2)
# 39.5: two slides swap sides and back around a lens drawn in grey (the guide, draft).
# 43.5-43.75: two slides open to the middle, narrow to the edges and open again, ending on the edges in
# the same tick as the two critical traces in the middle (compare.py lists them): the slides cover them
# to their last moment, so the hands holding them touch them, as in PJSK.
# 19 (check.py: a key on a long note): the hourglass's neck, PJSK's own.

# 30.5: the last short hold releases between two outer ups.
# Close both hands in on the two middle keys after the rest.
e.line(30.5, 0, 30.875, 4)
e.line(30.5, 12, 30.875, 8)
save(e, 100, 29)
