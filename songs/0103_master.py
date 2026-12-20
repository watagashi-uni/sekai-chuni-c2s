"""ニジイロストーリーズ MASTER"""
from song import *
e = start()
# 40: the staggered slides release together. Both hands
# wait above the same outside keys until the chord returns.
for x in (1, 13):
    e.line(40.25, x, 40.75, x)
save(e, 103, 29)
