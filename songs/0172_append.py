"""Happy Halloween APPEND"""
from song import *
e = start()
# 2.75: the right tap leads left over four narrow traces, one lane
# every 0.0625 s. Keep sliding past the end of the short guide
# instead of rubbing right four times. The next left tap is separate.
e.cut(2.75, 12)
assert e.clear(2.78, 2.9, ('FLK',)) == 4
e.slide((2.75, 12, 3), (2.78125, 11, 2, False), (2.8125, 9, 3, False),
        (2.84375, 8, 3, False), (2.875, 7, 2))
# 20.875-21.5: each finger joins the fan on its own eighth. Keep all
# four heads and let both hands lift together.
# 51.5 and 55.5: the two parallel arcs have different release times.
# Preserve the edge handoff at the shorter one's end.

# 10 and 14: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((10.5, 12, 8), (14.5, 0, 0)):
    e.line(m, x, m+0.375, y)
# 35 and 39: alternate the slide releases over the rests, starting on
# the right.
for m, x, y in ((35+17/24, 8, 12), (39+17/24, 4, 0)):
    e.line(m, x, m+7/24, y)
# 42 and 46: alternate the slide releases over the rests, starting on
# the left.
for m, x, y in ((42+17/24, 0, 4), (46+17/24, 12, 8)):
    e.line(m, x, m+0.125, y)
# 43: open out from the paired slide releases to the next chord.
e.line(43+17/24, 4, 44, 0)
e.line(43+17/24, 8, 44, 12)
# 47: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(47+17/24, 4, 48)
e.line(47+17/24, 8, 48, 12)
save(e, 172, 26)
