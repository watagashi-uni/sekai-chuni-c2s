"""potatoになっていく APPEND"""
from song import *
e = start()
# 2.625, 18.5: keep the shaking strips and their bends. The hand
# already covers the keys the narrow strip crosses on each jump.
# 9-10, 37.625 and 44-49: PJSK alternates held pairs and taps that
# overlap the inner strip. One hand can cover both holds while the
# other strikes the wide taps, then lift together on the half bar.
# 40.25: the second slide opens from a full-width head over the
# middle strip. Preserve the two paths that form the loop at 41.

# 4-7: bring both hands in from the outer lifts to the narrower chord.
for m in (4.5, 5.5, 6.5, 7.5):
    e.line(m, 0, m+0.25, 4)
    e.line(m, 11, m+0.25, 9)
# 16 and 17: bring each raised hand back on its next tap after the gap.
for m, x, y in ((16.25, 8, 11), (16.75, 4, 0), (17.25, 4, 0)):
    e.line(m, x, m+0.25, y)
# 27, 30 and 31: hold both lifts through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((27.5, 0, 4), (27.5, 9, None), (30.5, 0, 4), (30.5, 8, None), (31.5, 0, None),
                (31.5, 9, 8)):
    e.line(m, x, m+0.25, y)
# 28-33: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((28.5, 0, 1), (28.5, 9, 9), (29, 1, 0), (29, 9, 8), (29.5, 0, 0), (29.5, 8, 8),
                (32.5, 0, 0), (32.5, 9, 8), (33, 0, 1), (33, 8, 9), (33.5, 1, 0), (33.5, 9, 8)):
    e.line(m, x, m+0.25, y)
save(e, 52, 25)
