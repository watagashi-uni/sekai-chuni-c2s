"""メランコリック MASTER"""
from song import *
e = start()
# m56.25: follow the guide on the floor from the non-flick head.
e.ground()

# m9: the guide ends on a flick. Lift from the strip.
e.long(9, 0, end=True).air = 'AUL'
e.long(80, 0, end=True).air = 'AUR'

# m41.75: carry the lifts across the gap to the next keys.
e.line(41.75, 0, 42, 0)
e.kind(41.75, 7, 'CHR')
e.line(41.75, 7, 42, 11)
e.line(62.75, 0, 63, 0)
e.line(62.75, 8, 63, 7)
e.line(70.75, 3, 71, 0)
e.line(70.75, 8, 71, 8)
save(e, 369, 27)
