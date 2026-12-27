"""右肩の蝶 MASTER"""
from song import *
e = start()
# m19.875, 55.875 and 71.875. The gold hit sits beside the
# bend, so keep its inner edge clear without trimming the slide.
# m32 and 40. Right can take the full up after the left lift.
# m43. Each hand lifts on alternate pairs, 429 ms apart.
# m61.6875-65.625. Keep both wing outlines and the separate
# crossing strokes with their staggered starts.

# 16-20 and 72-73: sustain the flicks over the ground notes on the
# other side. Land on the next slide for that hand.
for m, x, y in ((16, 9, 12), (20, 11, 8), (72, 0, 0), (73, 11, 11)):
    e.line(m, x, m+0.1875, y)
# 16, 22, 39 and 57: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((16.75, 11, 8), (22.75, 0, 0), (39.625, 8, 8), (57.75, 11, 12)):
    e.line(m, x, m+0.1875, y)
# 17: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(17.75, 0, 18, 0)
# 18 and 53: carry the left-hand flicks to the next hits while the
# right hand takes the offbeats.
for m in (18.75, 53.75):
    e.line(m, 0, m+0.25, 0)
save(e, 177, 31)
