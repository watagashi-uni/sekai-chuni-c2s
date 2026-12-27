"""the EmpErroR EXPERT"""
from song import *
e = start()
# 34.375-35.625: the right strip folds and shudders through
# three left flicks. Keep all three strikes, then hold the last
# lift to the left pickup at the exact end of the strip.
e.kind(34.875, 2, 'CHR')
e.line(34.875, 2, 35.625, 2)
# 120-124.5: the rapid changes of the inner edge are an effect.
# The right edge stays held through all 130 points.

# 103-104 and 111-112: keep the four real repeats 62 ms after the
# inward diagonals and the returning bends. Protect them from the
# sliding finger without changing the taps on the opposite side.
for m, k in ((103.6875, 4), (104.5625, 7), (111.5625, 12), (112.5625, 0)):
    e.kind(m, k, 'CHR')

# 42-48: alternate the flicks over the rests, starting on the right.
for m, x in ((42.375, 11), (43.125, 0), (43.875, 11), (45.875, 0), (46.625, 11), (47.375, 0),
             (48.125, 11)):
    e.line(m, x, m+0.375, x)
# 81 and 85: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((81, 0, None), (81, 11, 12), (85, 0, 0), (85, 11, None)):
    e.line(m, x, m+0.375, y)
# 89 and 93: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((89, 8, 12), (93, 0, 0)):
    e.line(m, x, m+0.5, y)
# 105 and 106: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((105.25, 12), (105.5, 0), (105.75, 12), (106, 0), (106.25, 12), (106.5, 0), (106.75, 12)):
    e.line(m, x, m+0.25, x)
# 114, 116 and 118: hold both flicks through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((114.75, 0, None), (114.75, 11, 12), (116.75, 0, None), (116.75, 12, 13),
                (118.75, 0, 4), (118.75, 13, None)):
    e.line(m, x, m+0.25, y)
save(e, 163, 31)
