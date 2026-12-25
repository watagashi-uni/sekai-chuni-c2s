"""ハッピーチートデー MASTER"""
from song import *
e = start()
# m34.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m20.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(20.75, 0, 'CHR')
e.line(20.75, 0, 21)
e.kind(20.75, 11, 'CHR')
e.line(20.75, 11, 21, 11)
e.line(21.75, 3, 22, 3)
e.line(21.75, 7, 22, 5)
e.line(22.75, 7, 23, 4)
e.line(22.75, 9, 23, 8)
e.line(23.75, 5, 24, 5)
e.line(23.75, 8, 24, 8)
save(e, 463, 26)
