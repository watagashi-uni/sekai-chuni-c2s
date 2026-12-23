"""ミライ MASTER"""
from song import *
e = start()
# 72.375 and 72.5: the right hand flicks outwards twice, 0.22 s apart,
# with nothing in between. Then both hands are up over a rest: down
# again on the fall that starts on the right.
e.air(72.375, 12, 'AUR')
e.line(72.5, 12, 72.75, 12)
e.line(72.5, 4, 72.875, 4)
# 1: the opening bar has one wide lift and then a short rest.
e.line(1, 8, 1.375, 8)
save(e, 180, 28)
