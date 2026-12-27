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

# 14: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(14.5, 12, 14.875, 7)
# 21 and 29: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x in ((21, 12), (21.5, 0), (29, 0), (29.5, 12)):
    e.line(m, x, m+0.25, x)
# 22 and 30: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((22, 12), (30, 0)):
    e.line(m, x, m+0.25, x)
# 43, 51, 95 and 103: keep both hands up from the lifts to the next
# pair of hits.
for m in (43.5, 51.5, 95.5, 103.5):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 11, m+0.25, 12)
save(e, 47, 29)
