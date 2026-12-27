"""生きる APPEND"""
from song import *
e = start()
# 16, 40, 83.5: PJSK's guides here only stay behind after a HOLD is let go, or lead the hand on to
# the next traces. As thin ribbons they are grey lines after a note that say nothing.
e.c.crushes = []
# 83.5: two guides go left in parallel. The hand on the centre
# hold moves out to the edge. The right tap takes its place on
# the next trace head, staying down until the lift at 86.
e.carry(83.5, 7, (83.625, 4, 3), (83.75, 1, 3))
e.carry(83.5, 12, (83.625, 9, 3), (83.75, 7, 2))
# 86: lift off the final strip. The two bars after the release
# jump at 10000x, so the guide cannot carry a playable AIR line.
e.air(86, 8)
save(e, 644, 32)
