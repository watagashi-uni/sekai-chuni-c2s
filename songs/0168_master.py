"""ダーリンダンス MASTER"""
from song import *

e = start()
# m22.875 and 23.375: the outside hand takes the next
# single swipe 196 ms later. Lift off the inside tip only.
# m29: four widening centre flicks alternate left and right.
# Each hand has 392 ms until its next lift.
for i, side in enumerate('LRL'):
    e.air(29 + i/8, 7, 'AU' + side)
save(e, 168, 30)
