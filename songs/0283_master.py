"""レイニースノードロップ MASTER"""
from song import *

e = start()
# m62/102: keep the two strips meeting at the middle, then
# lifting outside. m110.125: the right hand needs the centre
# up 156 ms later as the left takes the outside swipe.
# m112.875: keep the closing left strip and the whole zigzag.
save(e, 283, 30)
