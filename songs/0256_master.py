"""ダブルラリアット MASTER"""
from song import *
e = start()

# m24.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(24.5, 7, 24.75)
e.line(24.5, 12, 24.75, 11)
e.line(28.5, 0, 28.75, 0)
e.line(28.5, 12, 28.75, 11)
e.line(46.5, 4, 46.75, 0)
e.line(46.5, 8, 46.75, 12)
e.line(50.5, 0, 50.75, 0)
e.line(50.5, 12, 50.75, 12)
save(e, 256, 27)
