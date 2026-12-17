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
save(e, 172, 26)
