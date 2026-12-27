"""パラソルサイダー MASTER"""
from song import *

e = start()
# m2-5: the outside hand lands as the wide strip on the other
# side lifts. m12 and its mirror at m60: four shrinking flicks
# beside the gold stairs. Lift on two and four, 341 ms apart.
e.air(12.125, 4, 'AUL')
e.air(60.125, 11, 'AUR')

# 27, 28 and 29: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((27.5, 12), (28.5, 0), (29.5, 12)):
    e.line(m, x, m+0.1875, x)
save(e, 264, 30)
