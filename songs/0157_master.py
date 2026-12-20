"""マシュマリー MASTER"""
from song import *
e = start()
# 26, 41-42 and 49-50: protect the same-place tap 82 ms after the arc.
for m in (26.1875, 42.1875, 49.1875):
    e.kind(m, 7, "CHR")
for m in (41.1875, 50.1875):
    e.kind(m, 5, 'CHR')
# 46: the right up lasts to the next hold while the left
# hand follows the short arc. The hold still starts on 46.75.
e.kind(46.375, 12, 'CHR')
e.long(46.75, 12).ex = True
e.line(46.375, 12, 46.75)
# 52: the centre tip and the right tap lift with separate hands.
e.long(52.5, 7).air = 'AUR'
save(e, 157, 29)
