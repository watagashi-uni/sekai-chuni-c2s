"""ベノム MASTER"""
from song import *
e = start()
# 38 and 66: alternating raised halves of the chord resolve
# into a double lift. Each outer hand can still lift on the
# last offbeat, 197 ms before its next press.
e.air(38.875, 13)
e.air(66.875, 1)
save(e, 145, 29)
