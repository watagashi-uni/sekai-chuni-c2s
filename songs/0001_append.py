"""Tell Your World APPEND"""
from song import *
e = start()
# 0-7: keep the individual heads and the little width changes
# where several strips form a staircase. They carry distinct rhythms.
# 17.5-17.875: a plain tap with three traces on the same stationary
# guide. Keep the left hand down while the right lifts off its arc.
line, = e.c.lines
assert line.points[0][0] == e.t(17.5)
e.c.lines.remove(line)
e.cut(17.5, 4)
e.cut(17.875, 4)
e.hold(17.5, 17.875, 4, 4)
# 37.375, 37.875 and 61.375: two halves of each loop share a
# critical start. The companion arc has no judged head of its own.
# Use one yellow press for the pair and keep both curves intact.
for l in e.c.longs:
    if l.tick in (e.t(37.375), e.t(37.875), e.t(61.375)):
        l.ex = True
# 48: the full-width trace in the speed change is covered by all
# four held strips. Their staggered releases remain as written.
# 65-73: the shaking pairs trade sides, then spread into the final
# chord. Keep every jump and the four distinct release times.
save(e, 1, 26)
