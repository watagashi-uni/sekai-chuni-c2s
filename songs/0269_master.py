"""ロンリーユニバース MASTER"""
from song import *
e = start()

# m20: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(20, 0, 20.125)
e.line(20, 8, 20.125, 8)
e.line(30.75, 5, 31)
e.line(30.75, 8, 31)
save(e, 269, 27)
