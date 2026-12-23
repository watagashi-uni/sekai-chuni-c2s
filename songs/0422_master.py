"""JUMPIN’ OVER ! MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 2, 4: the strip comes to rest in the middle and a trace falls on
# every eighth of the bar after it. 52, 54: they lead it out to the side.
# The hand is still down: one strip, and the flick at its end lifts it.
for m in (2, 4, 52, 54): e.follow(m, 7)

# 49: the last chord closes to the middle in the empty bar. 67-73: the
# wave that the loose traces of the ending float on.
e.outline(49.25, 8)
e.outline(70, 8)

# 19, 35 and 37: a double flick and nothing on the next eighth. Both
# hands stay up until the next pair.
e.line(19, 13, 19.25, 13); e.line(19, 2, 19.375, 6)
e.line(35, 5, 35.25, 1); e.line(35, 13, 35.25, 10)
e.line(37, 2, 37.25, 2); e.line(37, 8, 37.25, 13)
save(e, 422, 28)
