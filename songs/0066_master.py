"""ハロ／ハワユ MASTER"""
from song import *
e = start()

# m25.25: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(25.25, 0, 'CHR')
e.line(25.25, 0, 25 + 11/24, 0)
e.kind(25.25, 12, 'CHR')
e.line(25.25, 12, 25 + 11/24)
e.kind(27.5, 0, 'CHR')
e.line(27.5, 0, 27 + 17/24)
e.kind(27.5, 12, 'CHR')
e.line(27.5, 12, 27 + 17/24, 7)
e.kind(30.25, 0, 'CHR')
e.line(30.25, 0, 30 + 11/24)
e.kind(30.25, 12, 'CHR')
e.line(30.25, 12, 30 + 11/24, 7)
save(e, 66, 27)
