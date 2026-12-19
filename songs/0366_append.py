"""NEO APPEND"""
from song import *
e = start()
# m20: sweep left from the right tap into the gold centre.
# The second strip at 20.5 is a trace head on the same hold.
# Keep it as a relay. The other hand brushes back from the
# left tap across the exposed edge of the trace.
e.note(20.1875, 10).flick = 'L'
e.drop(20.25, 8)
e.drop(20.5, 8)
e.slide((20.25, 5, 6), (20.5, 5, 6), (20.625, 5, 6), ex=True)
e.note(20.4375, 3).flick = 'R'
# 53.75, 55.75: long notes whose edges twitch twelve times: an effect, kept as PJSK draws it.
# 25.15625: follow the widening traces through the final left
# flick in one motion while the other hand still holds the right.
e.swipe(25 + 5/32, 9, 'L')
save(e, 366, 32)
