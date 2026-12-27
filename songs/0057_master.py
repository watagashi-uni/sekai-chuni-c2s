"""アイドル新鋭隊 MASTER"""
from song import *
e = start()
# 5, 9, 57 and 61: the arc takes one hand for the full run.
# The other plays three consecutive flicks 170 ms apart,
# including the inward left-hand steps in 57.
for m, x, y, way in ((5, 9, 11, 'AUR'), (9, 3, 1, 'AUL'),
                     (57, 0, 3, 'AUL'), (61, 9, 11, 'AUR')):
    e.air(m+.5, x, way)
    e.air(m+.625, y, way)

# 5 and 9: alternate the flicks over the rests, starting on the right.
for m, x in ((5.75, 12), (9.75, 0)):
    e.line(m, x, m+0.25, x)
# 32-34 and 48-50: sustain the hold releases over the offbeats on the
# other side. Land on the next hold for that hand.
for m, x in ((32.75, 0), (34.75, 0), (48.75, 12), (50.75, 11)):
    e.line(m, x, m+0.25, x)
# 33-35 and 49-51: bring each raised hand back on its next hit after
# the gap.
for m, x, y in ((33.75, 0, 0), (35.75, 0, 0), (49.75, 12, 11), (51.75, 11, 12)):
    e.line(m, x, m+0.25, y)
# 56 and 60: hold both flicks up to the next chord.
for m, x, y in ((56.25, 0, 0), (56.25, 8, 8), (60.25, 0, 4), (60.25, 8, 12)):
    e.line(m, x, m+0.375, y)
save(e, 57, 29)
