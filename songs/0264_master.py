"""パラソルサイダー MASTER"""
from song import *

e = start()
# m2-5: the outside hand lands as the wide strip on the other
# side lifts. m12 and its mirror at m60: four shrinking flicks
# beside the gold stairs. Lift on two and four, 341 ms apart.
e.air(12.125, 4, 'AUL')
e.air(60.125, 11, 'AUR')
save(e, 264, 30)
