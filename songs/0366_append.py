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

# 14 and 16: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((14.25, 0, 4), (14.25, 11, None), (16.25, 0, None), (16.25, 11, 8)):
    e.line(m, x, m+0.25, y)

# 30: the sweep finishes on a left trace beside the other leftward
# flick. Raise both hands together off the two separate halves.
e.air(30, 0, 'AUL')

# 41.5: the first two strokes move right like the next two. At 58.25
# the three traces come in from the right tap.
for m in (41.5625, 41.8125):
    e.flicks(m, 1/16, 'RRR')
e.flicks(58.3125, 1/16, 'LLL')
save(e, 366, 32)
