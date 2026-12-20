"""名も無き革命 MASTER"""
from song import *
e = start()
# 5 and 66: the next hit comes 81 ms after the moving tip.
e.kind(5.0625, 4, 'CHR')
e.kind(66.0625, 0, 'CHR')
# 8: hold both arms over the full bar of space. The middle
# pickup takes one hand, then both take the outward chord.
for x in (0, 12):
    e.kind(8.25, x, 'CHR')
    e.line(8.25, x, 9.25)

# 46-49: the two lifts land together. Only the right hangs
# over the long sweep; return it over the right tap, as the
# left tip rises and comes back to the first short hold.
for x, y in ((0, 0), (8, 4)):
    e.line(46.875, x, 47.25, y)
e.line(48, 4, 49.5, 11)
e.long(49.5, 0).ex = True
e.line(49.25, 7, 49.5, 0)
save(e, 359, 29)
