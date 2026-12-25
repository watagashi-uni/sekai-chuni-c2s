"""世界の歩き方 MASTER"""
from song import *
e = start()
e.flow()

# m8.75: lift from the closing strip for the central up trace.
for m in (8.75,):
    e.cut(m, 7)
    e.long(m, 7, end=True).air = 'AIR'
save(e, 739, 28)
