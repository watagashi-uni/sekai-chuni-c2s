"""グリーンライツ・セレナーデ MASTER"""
from song import *
e = start()
# m52.375. Keep the five shaking slides separate. Each new
# alternating head can be grazed by the preceding shake.

# m77.625 and 79.625. The hand opposite the outgoing slide flicks
# the centre first, then returns outside while the slide hand takes
# the second centre flick. The 0.15 s pair uses different hands.
e.air(77.625, 8, 'AUR')
e.air(79.625, 8, 'AUL')

# m95-97.5. The mirrored shapes share their inner edge only.
# Both curves can be held, through all five contractions.

# 36: keep the right hand up from the flick to the next hold while the
# left follows the long note.
e.line(36.75, 12, 37, 12)
# 39: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(39.375, 4, 8, 39.75, 4)
# 44, 50, 52 and 58: hold both flicks up to the next chord.
for m, x, y in ((44, 0, 0), (44, 12, 11), (50.875, 0, 0), (50.875, 8, 11), (52, 0, 0), (52, 12, 11),
                (58.875, 0, 0), (58.875, 8, 12)):
    e.line(m, x, m+0.25, y)
# 53: carry the left slide release outwards to the next tap.
e.line(53, 4, 53.25, 0)
# 63, 81 and 87: carry the left slide releases across the gaps to the
# next taps.
for m, x, y in ((63.5, 0, 3), (81.75, 0, 0), (87.75, 0, 4)):
    e.line(m, x, m+0.25, y)
save(e, 46, 32)
