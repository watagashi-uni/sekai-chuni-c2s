"""雨とペトラ MASTER"""
from song import *
e = start()
# 46, 54, 70 and 78: each arc runs into the key played
# 77 ms after its tip. Keep the intervening opposite hit intact.
for m, x in ((46, 7), (54, 5), (70, 0), (78, 12)):
    e.kind(m+.6875, x, 'CHR')

# 66: hold the up after the strobing wide strip until the
# entrance of the new chord, without changing the flash.
e.line(66.5, 7, 67)
e.long(67, 1).ex = True
save(e, 210, 29)
