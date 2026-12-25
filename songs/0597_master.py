"""その絵の名前は MASTER"""
from song import *
e = start()

# m31: keep the fan, with a single lift on each outer release.
for m, x in ((31.625, 12), (31.75, 0)):
    e.cut(m, x)
    e.long(m, x, end=True, slack=0).air = 'AIR'
save(e, 597, 26)
