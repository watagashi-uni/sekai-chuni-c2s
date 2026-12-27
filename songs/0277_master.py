"""フォニイ MASTER"""
from song import *
e = start()
# 14, 18 and 60-65: the response taps are 88 ms off a moving
# tip, down to 59 ms for the two triplet runs. Keep each attack.
for m, x in ((14.1875, 7), (14.5625, 0), (18.1875, 5), (18.5625, 12),
             (60.75, 7), (61+2/3, 0), (64.75, 5), (65+2/3, 11)):
    e.kind(m, x, 'CHR')
# 31: the first middle hit can lift left before the second chord.
e.air(31.625, 5, 'AUL')

# 53-55, 77-79 and 91-93: one up each then two up together.
# The breaks are real releases. Carry only the raised arms over
# the rests, keeping the independent ground curves on each side.
for m, x in ((54.25, 12), (54.75, 0), (55.25, 5), (78.25, 0),
             (78.75, 12), (79.25, 7), (92.75, 0), (93.25, 0)):
    e.long(m, x).ex = True
for m, x in ((53.875, 12), (54.375, 0), (54.875, 5), (54.875, 12),
             (77.875, 0), (78.375, 12), (78.875, 0), (78.875, 7),
             (91.875, 12), (92.375, 0)):
    e.line(m, x, m+.375, x)
e.line(92.875, 5, 93.25, 0)
e.line(92.875, 12, 93.25, 7)

# 56, 80 and 94: keep the jagged slides all the way up to the
# paired release, then guide each hand to its new starting lane.
for m, x in ((56.75, 4), (56.75, 12), (80.75, 0), (94.75, 0), (94.75, 5)):
    e.long(m, x).ex = True
for m, a, b, x, y in ((56.5, 0, 4, 4, 12), (80.5, 8, 12, 0, 12),
                       (94.5, 0, 9, 0, 5)):
    e.line(m, a, m+.25, x)
    e.line(m, b, m+.25, y)

# 98: a late three-panel touch on 7-8 can brush lane 9
# before the last offbeat in the middle.
e.kind(98.1875, 9, 'CHR')

# 44 and 52: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((44.25, 12), (52.25, 0)):
    e.line(m, x, m+0.25, x)
save(e, 277, 29)
