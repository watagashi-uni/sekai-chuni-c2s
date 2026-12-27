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

# 24.375: the unjudged branch meets its partner at the right edge.
# Carry that hand through the six stationary traces and the widening
# fan without a new press in the same spot.
branch = e.long(23.75, 1)
fan = e.long(24.40625, 13)
assert branch.points[-1][1:3] == fan.points[0][1:3] == (12, 4)
branch.points.extend(fan.points)
branch.air = fan.air
e.c.longs.remove(fan)

# 15: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(15, 4, 15.375)
e.line(15, 8, 15.375, 12)
# 16: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(16.5, 4, 16.75, 4)
# 32 and 56: hold both flicks up to the next chord.
for m, x, y in ((32.75, 0, 4), (32.75, 12, 8), (56.75, 0, 4), (56.75, 12, 12)):
    e.line(m, x, m+0.25, y)

# 24.75: the last trace of the fan flicks left. Lift on the full-width
# tip, leaving 400 ms to return to the chord.
e.air(24.75, 0, 'AUL')
save(e, 1, 26)
