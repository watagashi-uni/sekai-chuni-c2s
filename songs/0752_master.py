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
save(e, 752, 27)
