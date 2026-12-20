"""Nostalogic MASTER"""
from song import *
e = start()
# 23: left, left, right, right. Each hand has 214 ms per
# chord, with no sustained touch preventing the original lifts.
e.air(23.5, 1, 'AUL')
e.air(23.75, 8, 'AUR')
save(e, 13, 29)
