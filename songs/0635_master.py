"""ありのままのストーリーを MASTER"""
from song import *
e = start()

# m56-57: the zero-length strip and its up trace are one hit.
for m in (56.875, 57.375):
    e.cut(m, 12)
    e.air(m, 13)
save(e, 635, 28)
