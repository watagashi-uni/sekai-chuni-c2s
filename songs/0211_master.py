"""イフ MASTER"""
from song import *
e = start()

# m33: Keep the source lifts on the original hits and releases.
e.air(33, 0, 'AIR')
e.air(33.125, 0, 'AIR')
e.air(33.25, 0, 'AIR')
e.air(33.625, 5, 'AUL')

# m37.375: carry the lifts across the gap to the next keys.
e.kind(37.375, 4, 'CHR')
e.line(37.375, 4, 37.625, 11)
save(e, 211, 27)
