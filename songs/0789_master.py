"""天秤、指先で触れて MASTER"""
from song import *
e = start()
# m42: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m78: keep the left on the zigzag and the right on its exit.
e.follow(78, 4)
save(e, 789, 28)
