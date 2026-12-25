"""Saika MASTER"""
from song import *
e = start()
# m8.375: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m36-39: swipe onto the next four keys. Leave the previous
# hold's four keys clear and keep the new short hold distinct.
for m, x in ((36.375, 0), (36.625, 12), (37.375, 12), (37.625, 0),
             (38.375, 0), (38.625, 12), (39.375, 12), (39.5, 8)):
    e.place(m, x, x, 4)
    e.long(m, x).ex = True

# m12: the guide ends on a flick. Lift from the strip.
e.long(12, 0, end=True).air = 'AIR'
e.long(48, 11, end=True).air = 'AUR'

# m56.8125: Keep the source lifts on the original hits and releases.
e.air(56.8125, 0, 'AUL')
e.air(35.875, 0, 'AIR')
e.air(39.875, 11, 'AIR')
e.air(41.875, 11, 'AIR')
e.air(43.875, 11, 'AIR')

# m28.25: carry the lifts across the gap to the next keys.
e.line(28.25, 0, 28.5, 5)
e.line(28.25, 7, 28.5)
e.line(28.75, 5, 29, 7)
e.line(28.75, 12, 29)
save(e, 748, 28)
