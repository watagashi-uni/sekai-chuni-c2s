"""Don't Fight The Music EXPERT"""
from song import *
from draft import guard
e = start()
# 35: the seven lifts alternate, starting with the right
# slide tip. Each hand has 205 ms between turns. Carry the
# last right lift to the right-hand landing after the break.
e.long(35, 12, end=True).air = 'AIR'
for i, x in enumerate((5, 9, 3, 8), 1): e.air(35 + i/12, x)
e.line(35.5, 10, 36, 12)

# 46, 50, 86 and 90: leave the four flashing strips intact.
# Protect the real hit under the returning finger at each tip.
for m, k in ((46.6875, 1), (50.6875, 12), (86.1875, 5), (90.1875, 5)):
    e.kind(m, k, 'CHR')

# 113: the right hand can stay up through the wide left
# curve. 118: lift off the bent right strip to the stair.
e.line(113.375, 12, 114.5, 12)
e.line(118.5, 5, 119, 12)

# 57 and 97: each diagonal has a separate attack on the
# next group of keys. Keep all three changes of hand in
# this pre-trace chart before protecting the swept notes.
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 164, level=30)
