"""ストラタでまちあわせ MASTER"""
from song import *
e = start()
# m9: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m28: the full-width up trace releases the short hold.
e.cut(28.625, 8)
e.long(28.5, 8).air = 'AIR'

# m28.625: carry the lifts across the gap to the next keys.
e.line(28.625, 0, 28.828125, 8)
save(e, 738, 27)
