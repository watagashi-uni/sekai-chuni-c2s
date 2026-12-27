"""回る空うさぎ MASTER"""
from song import *
e = start()

# 48-49: the right hand has five ups against the left-hand
# pulse. Keep the first four aloft to the intervening offbeat.
# Only the fifth has a right-hand landing of its own.
for m, x in ((48, 9), (48.25, 7), (48.5, 9), (48.75, 8)):
    e.line(m, x, m+.125)
e.line(49, 7, 49.25, 12)
save(e, 607, 25)
