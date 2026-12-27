"""きゅうくらりん MASTER"""
from song import *
e = start()
# m47.375. Keep both starts, including the longer shaking
# path that carries on while the other hand changes notes.
# m51-52. The offset pairs really are six ticks apart.
# m67 and 73. Keep the shrinking crossings and the short
# shakes with their opposite taps. The two hits caught by
# the moving edges at 73.125 and 73.625 stay gold.

# 14: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x in ((14, 3), (14.5, 9)):
    e.line(m, x, m+0.25, x)
# 15, 32, 83 and 87: hold both lifts up to the next chord.
for m, x, y in ((15.5, 4, 0), (15.5, 8, 12), (32, 5, 0), (32, 8, 12), (83.75, 0, 0), (83.75, 8, 11),
                (87.75, 0, 0), (87.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 26 and 27: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((26, 11, 12), (27, 0, 0)):
    e.line(m, x, m+0.25, y)
# 42 and 75: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((42, 0, 4), (75.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 66: bring both hands in from the outer lifts to the narrower chord.
e.line(66.5, 0, 67, 0)
e.line(66.5, 13, 67, 8)
# 70-72 and 91: bring each raised hand back on its next hit after the
# gap.
for m, x, y in ((70, 11, 12), (71.875, 12, 8), (72.125, 0, 5), (91.75, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 361, 31)
