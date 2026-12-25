"""このまんまでいこう MASTER"""
from song import *
e = start()
# m61.25: follow the guide on the floor from the non-flick head.
e.ground()

# m64.75: lift from the closing strip for the central up trace.
for m in (64.75,):
    e.cut(m, 4)
    e.long(m, 4, end=True).air = 'AIR'
save(e, 642, 28)
