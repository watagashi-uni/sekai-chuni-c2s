"""88☆彡 APPEND"""
from song import *
e = start()
# 22.29: after the slide to the left edge, keys of one lane go across the field in eleven steps of 0.057 s:
# the hand slides back with them.
for i in range(11): e.cut(22+(7+i)/24, round(i*4/3)+1)
e.slide((22+7/24, 1, 2), (22+17/24, 14, 2), ex=True)
# 54.75: the right hand takes the long note at the edge and the key beside it: it cannot lift for that one.
e.air(54.75, 10, '')
# 88.43: the last star is as wide as the field, its legs too flat for the draft to see as strokes.
e.c.crushes = [z for z in e.c.crushes if z.tick < e.t(88)]
e.draw((88.42, 3.5), (88.515, 14.2), (88.515, 1.8), (88.42, 12.5), (88.59, 8), (88.42, 3.5), color='BLK')
# 21.40625: the six traces travel right across the held centre strip.
# Play the entire crossing in one swipe with the free hand.
e.swipe(21 + 13/32, 4, 'R')
save(e, 224, 32)
