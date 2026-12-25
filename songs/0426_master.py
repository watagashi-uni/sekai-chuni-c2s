"""On&On MASTER"""
from song import *
e = start()
# m1.5: follow the guide on the floor from the non-flick head.
e.ground()

# m30-31: only the opposite trace swipes. The held hand
# already catches the gold trace at each outer release.
e.cut(30.5, 11)
e.cut(31.5, 0)
save(e, 426, 27)
