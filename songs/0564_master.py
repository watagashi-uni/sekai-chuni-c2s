"""そこに在る、光。 MASTER"""
from song import *
e = start()
# m17.625: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m17.875: the guide ends on a flick. Lift from the strip.
e.long(17.875, 0, end=True).air = 'AIR'
e.long(19.625, 11, end=True).air = 'AIR'
e.long(21.25, 0, end=True).air = 'AIR'
e.long(21.875, 0, end=True).air = 'AIR'
e.long(23.625, 11, end=True).air = 'AIR'
e.long(33.25, 0, end=True).air = 'AIR'
e.long(41.25, 0, end=True).air = 'AIR'

# m35: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(35, 8, 35.25)
e.line(39, 0, 39.25)
save(e, 564, 26)
