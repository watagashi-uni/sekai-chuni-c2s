"""い〜やい〜やい〜や MASTER"""
from song import *
e = start()
# m21: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m47: lift the shorter arm while the longer one widens.
e.cut(47.5, 5)
e.long(47.25, 5).air = 'AIR'

# m43: the guide ends on a flick. Lift from the strip.
e.long(43, 11, end=True).air = 'AUR'

# m48.375: The expanding four-hit runs lift towards the same edge.
e.air(48.375, 3, 'AUR')
e.air(48.625, 5, 'AUR')
e.air(52.375, 8, 'AUL')
e.air(52.625, 3, 'AUL')

# m14.625: carry the lifts across the gap to the next keys.
e.line(14.625, 3, 14.875, 5)
e.line(14.625, 11, 14.875, 12)
e.line(53.25, 3, 53.5, 0)
e.line(53.25, 8, 53.5, 12)

# m1-4: trace pairs drift away from three real strikes.
for m, x in ((1, 8), (2, 5), (3, 11)):
    e.follow(m, x)
# m38-40: keep each group of three edge traces under one hand.
for m, x in ((38, 0), (39, 13), (40, 0)):
    e.clear(m + .25, m + .76, kinds=('FLK',), keys=(x, x + 3))
    e.hold(m + .25, m + .75, x, 3, ex=True)
save(e, 670, 27)
