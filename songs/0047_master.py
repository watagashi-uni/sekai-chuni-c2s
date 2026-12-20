"""メルト MASTER"""
from song import *
e = start()
# 43/51 and 95/103: one hand lifts on the gold accent while the
# opposite slide lasts exactly to its landing. Keep the line upright.
for m, x in ((43, 4), (51, 10), (95, 4), (103, 10)):
    e.line(m, x, m+.375)

# 86: the right hand lifts from the centre and again at the edge.
e.air(86.375, 7)

# 100/108: lift off the curved tip through the same dotted beat.
# Give the returning hand its landing on the next original tap.
for m, x, y in ((100.375, 6, 4), (108.375, 9, 10)):
    e.line(m, x, m+.375)
    e.kind(m+.375, y, 'CHR')
save(e, 47, 29)
