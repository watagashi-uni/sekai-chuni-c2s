"""エメラルド MASTER"""
from song import *
e = start()
e.flow()

# m46-48: the plain trace sits under the moving hand.
# Only the other hand swipes away from the middle.
for m, x in ((46.5, 8), (47.5, 8), (48.5, 0)):
    e.cut(m, x)
# m55: both inner and outer pairs lift on their own tails.
for m, x in ((55 + 282/384, 3), (55 + 282/384, 9), (55.75, 0), (55.75, 12)):
    e.cut(m, x)
    e.long(m, x, end=True).air = 'AIR'
save(e, 730, 28)
