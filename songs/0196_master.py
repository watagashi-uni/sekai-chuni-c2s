"""オーダーメイド MASTER"""
from song import *
e = start()

# m24.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(24.5, 0, 24.625, 0)
e.line(24.5, 11, 24.625)
e.kind(26, 0, 'CHR')
e.line(26, 0, 26.125)
e.line(26, 11, 26.125, 11)
e.line(27, 0, 27.125, 0)
e.kind(27, 5, 'CHR')
e.line(27, 5, 27.125)
save(e, 196, 26)
