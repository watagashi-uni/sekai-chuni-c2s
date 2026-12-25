"""Who? MASTER"""
from song import *
e = start()
# m0: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m43.5: the guide ends on a flick. Lift from the strip.
e.long(43.5, 13, end=True).air = 'AIR'
e.long(45.5, 13, end=True).air = 'AIR'
e.long(46.5, 13, end=True).air = 'AIR'
e.long(47.5, 13, end=True).air = 'AIR'

# m43.5: The pairs of outward flicks change sides every half bar.
e.air(43.5, 0, 'AUL')
e.air(44, 9, 'AUR')
e.air(44.5, 0, 'AUL')
e.air(45, 9, 'AUR')
e.air(45.5, 0, 'AUL')
e.air(46, 9, 'AUR')
e.air(46.5, 0, 'AUL')
e.air(47, 9, 'AUR')
e.air(47.5, 0, 'AUL')

# m43.625: carry the lifts across the gap to the next keys.
e.kind(43.625, 0, 'CHR')
e.line(43.625, 0, 44, 3)
e.kind(44.125, 9, 'CHR')
e.line(44.125, 9, 44.5, 9)
e.kind(44.625, 0, 'CHR')
e.line(44.625, 0, 45, 3)
e.kind(45.625, 0, 'CHR')
e.line(45.625, 0, 46, 3)
e.kind(46.125, 9, 'CHR')
e.line(46.125, 9, 46.375, 8)
e.kind(46.625, 0, 'CHR')
e.line(46.625, 0, 47, 3)

# m40/48: a single out-and-back beside the other arm.
for m, x in ((40.125, 0), (48.125, 11)):
    e.kind(m, x, 'CHR')
    e.follow(m, x)

# m28.25: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(28.25, 4).ex = True
e.long(53.25, 4).ex = True
save(e, 680, 27)
