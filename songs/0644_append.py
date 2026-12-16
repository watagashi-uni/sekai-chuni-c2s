"""生きる APPEND"""
from song import *
e = start()
# 16, 40, 83.5: PJSK's guides here only stay behind after a HOLD is let go, or lead the hand on to
# the next traces. As thin ribbons they are grey lines after a note that say nothing.
e.c.crushes = []
# 86: the last HOLD ends on a flick up and its guide goes on for two bars of the last chord: the arm stays up.
e.line(86, 8, 88)
save(e, 644, 32)
