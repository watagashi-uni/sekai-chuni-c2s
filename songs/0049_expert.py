"""初音ミクの消失 EXPERT"""
from song import *
from draft import guard
e = start()
# 24, 42, 44 and 54: these are genuine alternating pickups
# on adjacent keys in the pre-trace chart. Keep both heads
# of each pair and all the flashing edges at 78.
# 28 and 50: carry the lifts to the first chord after each rest.
e.kind(28.75, 7, 'CHR')
e.line(28.75, 7, 29.25, 6)
e.line(50.75, 6, 51.25, 2)

# 65 and 67: the hand opposite the last curl stays up and
# comes back on the outside hit. Mirror the second landing.
for m, k in ((65.625, 1), (67.625, 13)):
    e.kind(m, k, 'CHR')
    e.line(m, k, m + .625, k)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 49, level=30)
