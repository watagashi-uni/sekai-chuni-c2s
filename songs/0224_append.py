"""88☆彡 APPEND"""
from song import *
e = start()
# 22.29: after the slide to the left edge, keys of one lane go across the field in eleven steps of 0.057 s:
# the hand slides back with them.
for i in range(11): e.cut(22+(7+i)/24, round(i*4/3)+1)
e.slide((22+7/24, 1, 2), (22+17/24, 14, 2), ex=True)
# 31.5: two consecutive right-going guides both start on gold
# taps. Slide from each tap in turn, releasing the first at the
# right edge just as the second hand starts on the left.
grounded = e.ground(31.5, 31.5)
assert grounded == [31.5]
e.long(31.75, 0).ex = True
# 54.75: the right hand takes the long note at the edge and the key beside it: it cannot lift for that one.
e.air(54.75, 10, '')
# 88.43: the last star is as wide as the field, its legs too flat for the draft to see as strokes.
e.c.crushes = [z for z in e.c.crushes if z.tick < e.t(88)]
e.draw((88.42, 3.5), (88.515, 14.2), (88.515, 1.8), (88.42, 12.5), (88.59, 8), (88.42, 3.5), color='BLK')
# 21.40625: the six traces travel right across the held centre strip.
# Play the entire crossing in one swipe with the free hand.
e.swipe(21 + 13/32, 4, 'R')

# 47.625: sweep right off the last gold note. At 64.09375
# one brush starts at the left wall, the other leaves the
# right hold. They meet at the gold head before the jump.
e.flick(47+17/24, 11, 'R')
e.flick(64+6/64, 0, 'R')
e.flick(64+7/64, 3, 'R')
e.flick(64+7/64, 11, 'L')

# 15: hold both hold releases up to the next chord.
e.line(15.75, 0, 16, 0)
e.line(15.75, 8, 16, 8)
# 17: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(17.375, 0, 17.625)
e.line(17.375, 8, 17.625, 12)
# 20: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(20, 0, 20.25, 4)
save(e, 224, 32)
