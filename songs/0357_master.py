"""ブループラネット MASTER"""
from song import *

e = start()
# m18.875: the right arc continues into the left through a
# visible step. Keep the opposite taps and switch hands at m19.875.
# m39 and 73: three outward flicks move towards the middle
# while the other hand taps on the outside. Adjacent lifts on
# this hand are 242 ms apart. Keep the first and third.
for m, x, way in ((39, 11, 'AUR'), (73, 4, 'AUL')):
    e.air(m, x, way)
    e.air(m + 3/16, 8, '')
# m77: the gold centre flicks alternate L-R-L. Each hand can
# come down on its own outer tap before the next lift.
e.air(77, 7, 'AUL')
e.air(77.1875, 9, 'AUR')
# m60-62 and 82.25-83.75: preserve the changing widths and
# the original rapid jumps through the staircase.
save(e, 357, 30)
