"""千年の独奏歌 MASTER"""
from song import *
e = start()

# m1: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(1, 0, 1.21875)
e.line(1, 8, 1.21875, 11)
e.kind(22.5, 5, 'CHR')
e.line(22.5, 5, 22.6875, 5)
e.kind(22.5, 11, 'CHR')
e.line(22.5, 11, 22.6875)
e.line(53.5, 0, 53.75)

# 26: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(26.875, 12, 27, 12)
save(e, 223, 27)
