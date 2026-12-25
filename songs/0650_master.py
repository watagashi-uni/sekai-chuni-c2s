"""あの夏が飽和する。 MASTER"""
from song import *
e = start()
# m7.75: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m8: the guide ends on a flick. Lift from the strip.
e.long(8, 12, end=True).air = 'AUR'

# m32.125: Keep the source lifts on the original hits and releases.
e.air(32.125, 4, 'AUL')
e.air(33.125, 5, 'AUR')

# m5.25: carry the lifts across the gap to the next keys.
e.kind(5.25, 3, 'CHR')
e.line(5.25, 3, 5.375, 7)
e.kind(5.75, 0, 'CHR')
e.line(5.75, 0, 5.875, 3)
e.kind(6.25, 9, 'CHR')
e.line(6.25, 9, 6.375, 5)
e.kind(7.25, 3, 'CHR')
e.line(7.25, 3, 7.375, 7)
save(e, 650, 28)
