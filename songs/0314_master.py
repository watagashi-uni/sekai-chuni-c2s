"""陽だまりのセツナ MASTER"""
from song import *
e = start()
# 44-45 and 56-57: a pair of strips swings out, is flicked up and
# half a bar of rest follows, twice in a row. Both hands stay up over
# it and come down on the next pair.
for m, x, y, n, v in ((44.25, 0, 0, 13, 13), (45, 5, 0, 8, 8),
                      (56.25, 7, 7, 12, 11), (57, 0, 0, 4, 8)):
    e.line(m, x, m+.5, y)
    e.line(m, n, m+.5, v)

# 3 and 52: bring each raised hand back on its next tap after the gap.
for m, x, y in ((3, 0, 3), (52.5, 4, 3), (52.75, 8, 8)):
    e.line(m, x, m+0.25, y)
# 25: open out from the paired flicks to the next chord.
e.line(25.5, 4, 25.75, 0)
e.line(25.5, 8, 25.75, 12)
# 61: the paired lifts lead to a single wide hit. Keep both hands up to
# that beat.
e.land_pair(61.5, 0, 8, 62, 0)
# 92 and 93: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((92.25, 0, 0), (93, 13, 12), (93.75, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 314, 28)
