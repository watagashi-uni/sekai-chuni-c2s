"""上弦の月 MASTER"""
from song import *
e = start()
e.flow()

# m2-3: each zigzag stays under one hand while the other taps.
e.follow(2, 3)
e.follow(3, 11)
save(e, 658, 28)
