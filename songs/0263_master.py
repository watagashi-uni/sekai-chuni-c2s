"""Highlight MASTER"""
from song import *
e = start()
# 30: both strips close in the middle and are flicked up over half an
# empty bar. Up with both hands, down on the pair at 31.
e.line(30.5, 5, 31, 5)
e.line(30.5, 8, 31, 13)
# 34-46: every second bar opens with a wide gold key flicked outwards
# while the other hand starts a strip. That hand has nothing to play
# until the strip on its own side a beat later: it stays up to there.
# 40 and 48 look alike, but the next key comes after half a beat.
for m, x, y in ((34, 7, 12), (36, 0, 0), (38, 7, 7), (42, 0, 0), (44, 7, 11), (46, 0, 5)):
    e.line(m, x, m+.25, y)

# 35 and 37: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((35.375, 12), (37.375, 0)):
    e.line(m, x, m+0.25, x)
# 40 and 48: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((40.625, 12), (48.625, 0)):
    e.line(m, x, m+0.25, x)
save(e, 263, 28)
