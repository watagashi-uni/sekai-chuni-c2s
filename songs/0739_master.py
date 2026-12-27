"""世界の歩き方 MASTER"""
from song import *
e = start()
e.flow()

# m8.75: lift from the closing strip for the central up trace.
for m in (8.75,):
    e.cut(m, 7)
    e.long(m, 7, end=True).air = 'AIR'

# m42.375: Keep the source lifts on the original hits and releases.
e.air(42.375, 4, 'AIR')

# m18.75: carry the lifts across the gap to the next keys.
e.kind(18.75, 0, 'CHR')
e.line(18.75, 0, 19, 0)
e.kind(18.75, 5, 'CHR')
e.line(18.75, 5, 19, 8)
e.kind(31.75, 0, 'CHR')
e.line(31.75, 0, 32, 3)
e.kind(31.75, 9, 'CHR')
e.line(31.75, 9, 32, 11)

# 2, 4 and 17: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((2, 4, 4), (4, 8, 8), (17, 11, 9)):
    e.line(m, x, m+0.25, y)
# 2, 16 and 50: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((2.5, 3, 4), (16.625, 0, 3), (50.875, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 12-16 and 46-50: carry the left-hand slide releases to the next taps
# while the right hand takes the long notes.
for m, x, y in ((12, 4, 0), (16, 3, 0), (46, 3, 0), (50, 3, 0)):
    e.line(m, x, m+0.125, y)
# 20, 21 and 23: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((20.75, 12, 9), (21.25, 0, 1), (23.25, 11, 9)):
    e.line(m, x, m+0.25, y)
# 21 and 23: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((21.75, 11, 8), (23.75, 0, 4)):
    e.line(m, x, m+0.125, y)
# 41: alternate the flicks over the rests, starting on the right.
for m, x, y in ((41.375, 7, 9), (41.875, 1, 0)):
    e.line(m, x, m+0.125, y)
save(e, 739, 28)
