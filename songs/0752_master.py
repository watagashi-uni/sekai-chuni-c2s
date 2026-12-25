"""アヤノの幸福理論 MASTER"""
from song import *
e = start()
e.flow()

# m20: the first left lift belongs to the slide. Strike the
# right half, then both halves, then the whole field once.
e.clear(20.25, 20.51)
e.clear(20.75, 20.76)
e.long(20, 0).air = 'AUL'
e.add('CHR', 20.25, 5, 11, air='AUR')
e.add('TAP', 20.5, 0, 8, air='AUL')
e.add('TAP', 20.5, 8, 8, air='AUR')
e.add('TAP', 20.75, 0, 16, air='AIR')

# m8.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(8.75, 0, 9)
e.line(8.75, 11, 9)
e.kind(20.75, 0, 'CHR')
e.line(20.75, 0, 21, 5)
save(e, 752, 27)
