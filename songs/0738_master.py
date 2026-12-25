"""ストラタでまちあわせ MASTER"""
from song import *
e = start()
# m9: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m28: the full-width up trace releases the short hold.
e.cut(28.625, 8)
e.long(28.5, 8).air = 'AIR'
save(e, 738, 27)
