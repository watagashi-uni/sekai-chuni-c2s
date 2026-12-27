"""旅に帰る MASTER"""
from song import *
e = start()
# m1: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m8: the two guides mirror one another from the same
# centre strike. Keep both paths through the outer traces.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(8)]
e.cut(8.53125, 0)
right = e.long(8, 7)
left = [(t, round(16-x-w, 2), w, visible) for t, x, w, visible in right.points]
e.c.longs.append(Long('SLD', left, ex=True))

# m44.5: the guide ends on a flick. Lift from the strip.
e.long(44.5, 5, end=True).air = 'AIR'
e.long(52.5, 5, end=True).air = 'AIR'

# m49.75: Keep the source lifts on the original hits and releases.
e.air(49.75, 8, 'AIR')
e.air(49 + 2/3, 12, 'AIR')

# m60.6667: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(60 + 2/3, 5, 'CHR')
e.line(60 + 2/3, 5, 60 + 11/12, 4)
e.line(60 + 2/3, 12, 60 + 11/12)
e.line(61 + 2/3, 0, 61 + 11/12)
e.kind(61 + 2/3, 5, 'CHR')
e.line(61 + 2/3, 5, 61 + 11/12, 8)
e.kind(62 + 2/3, 5, 'CHR')
e.line(62 + 2/3, 5, 62 + 11/12, 8)
e.line(62 + 2/3, 12, 62 + 11/12)
e.line(63 + 2/3, 0, 63 + 11/12, 0)
e.kind(63 + 2/3, 5, 'CHR')
e.line(63 + 2/3, 5, 63 + 11/12)
e.line(64 + 2/3, 0, 64 + 11/12)
e.kind(64 + 2/3, 12, 'CHR')
e.line(64 + 2/3, 12, 64 + 11/12, 12)
e.kind(65 + 2/3, 0, 'CHR')
e.line(65 + 2/3, 0, 65 + 11/12, 0)
e.line(65 + 2/3, 12, 65 + 11/12)

# m79: the outside traces are already under the two arms
# before the final inward turn. Keep the turn visible.
for x in (1, 12):
    e.cut(79 + 200/384, x)
    arm = e.long(78 + 11/12, x)
    arm.points[-2] = (*arm.points[-2][:3], True)

# m16.1667: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(16 + 64/384, 9, 'CHR')
e.long(34 + 16/384, 1).ex = True
e.long(34 + 16/384, 12).ex = True

# 39 and 41: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((39+11/12, 7, 12), (41+11/12, 4, 0)):
    e.line(m, x, m+0.25, y)
# 53 and 59: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((53, 0, 4), (59, 12, 12)):
    e.line(m, x, m+1/6, y)
# 57: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(57, 0, 57+1/6, 0)
# 57: alternate the slide releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((57.25, 12), (57.5, 0), (57.75, 12)):
    e.line(m, x, m+1/6, x)
# 60: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(60, 8, 60.25, 12)

# 31: take the exposed right five keys and let the left play
# the three offbeats. At 33 pass the last broad attack back.
e.handoff(31, 11, 5)
e.handoff(33, 0, 9)

# 41-41.75: three quick transfers from one side to the other are
# linked by guides. Hold the moving arm through all three bends and
# keep the other hand on its curve.
for m, x, y in ((41, 11, 3), (41.25, 1, 9), (41.5, 9, 1)):
    e.lead_in(m, x, 8, y, tail=True)
save(e, 742, 27)
