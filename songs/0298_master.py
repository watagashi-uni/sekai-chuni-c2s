"""ネトゲ廃人シュプレヒコール MASTER"""
from song import *
e = start()
# m38-39 and 46-47. The lettering is made of real short
# notes. Each stroke has a head and release, even when both
# strokes last only a sixteenth. Keep the stops between them.
# m93. Both waves move together for two bars. Preserve the
# entire pair and lift on the two tails together at 95.

# 3, 7 and 100: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((3, 12, 12), (7, 0, 0), (100.75, 13, 8)):
    e.line(m, x, m+0.25, y)
# 14 and 22: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((14.75, 0), (22.75, 12)):
    e.line(m, x, m+0.25, x)
# 37: carry both lifts to the left in parallel across the rest.
e.line(37.875, 3, 38.25, 0)
e.line(37.875, 9, 38.25, 7)
# 95 and 99: open out from the paired lifts to the next chord.
for m, x, y in ((95, 3, 0), (95, 8, 12), (99, 0, 0), (99, 8, 13)):
    e.line(m, x, m+0.25, y)
save(e, 298, 31)
