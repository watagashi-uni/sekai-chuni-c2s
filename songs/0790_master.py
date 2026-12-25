"""ピッコーン！！ MASTER"""
from song import *
e = start()
# m25.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m17: stay on the left through the trace head as the right lifts.
e.carry(17.75, 0, (17.75 + 4/384, 0, 7))
save(e, 790, 28)
