"""再会 MASTER"""
from song import *
e = start()
e.flow()

# m67: both traces sit on the shared two-key release.
e.cut(67.5, 7)
e.long(67.5, 7, end=True).air = 'AIR'
save(e, 830, 27)
