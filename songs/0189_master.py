"""ノマド MASTER"""
from song import *
e = start()

# m16.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(16.75, 0, 16.9375, 0)
e.line(16.75, 13, 16.9375, 13)
e.line(17.75, 0, 17 + 23/24, 4)
e.line(17.75, 13, 17 + 23/24)
save(e, 189, 26)
