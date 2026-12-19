"""夜に駆ける MASTER"""
from song import *

e = start()
# m3-4: keep the two separate heads in each narrow diagonal.
# m50: right, left, right. The full-width accent can be taken
# with the left, so keep the right up immediately before it.
e.air(50.375, 12, 'AIR')
# m64: lift on the first and third left beats and answer on
# the right half of the final full-width chord.
e.air(64, 1, 'AIR')
save(e, 139, 30)
