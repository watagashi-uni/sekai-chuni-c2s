"""ブラック★ロックシューター MASTER"""
from song import *
e = start()

# m70.75: Keep the source lifts on the original hits and releases.
e.air(70.75, 11, 'AIR')

# m24: carry the lifts across the gap to the next keys.
e.kind(24, 0, 'CHR')
e.line(24, 0, 24.25, 0)
e.kind(24, 12, 'CHR')
e.line(24, 12, 24.25, 7)
e.line(28, 0, 28.25, 0)
e.line(28, 12, 28.25, 12)
e.line(65, 0, 65.25, 0)
e.line(65, 12, 65.25, 12)
e.line(69, 0, 69.25, 5)
e.line(69, 12, 69.25, 12)

# 12-17: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((12.75, 0, 4), (13.75, 0, 0), (14.75, 0, 0), (16.75, 8, 8), (17.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 31 and 32: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m, x in ((31.375, 3), (32, 0)):
    e.line(m, x, m+0.25, x)
# 70: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(70.375, 0, 70.75, 0)
save(e, 238, 27)
