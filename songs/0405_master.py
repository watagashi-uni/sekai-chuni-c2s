"""MOTTO!!! MASTER"""
from song import *
e = start()

# m14.625: Keep the source lifts on the original hits and releases.
e.air(14.625, 5, 'AUL')
e.air(48.25, 3, 'AUL')
e.air(49.25, 5, 'AUR')
e.air(56.25, 3, 'AUL')
e.air(57.25, 4, 'AUR')
e.air(68.625, 5, 'AUL')
e.air(47.75, 0, 'AUL')
e.air(55.75, 0, 'AUL')

# m19: carry the lifts across the gap to the next keys.
e.line(19, 0, 19.25, 0)
e.line(19, 8, 19.25, 7)
e.line(21, 0, 21.25, 5)
e.line(21, 11, 21.25, 11)
e.line(23, 0, 23.25, 5)
e.line(23, 8, 23.25, 11)
e.line(25, 0, 25.25, 0)
e.line(25, 11, 25.25, 7)
save(e, 405, 27)
