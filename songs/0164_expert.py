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

# 16 and 20: the paired flicks lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(16, 0, 12, 16.25, 4)
e.land_pair(20, 0, 12, 20.25, 4)
# 27: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(27.625, 0, 28, 0)
# 34: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(34, 0, 34.25, 0)
# 36 and 37: alternate the flicks over the rests, starting on the
# right.
for m, x in ((36.5, 12), (37.5, 0)):
    e.line(m, x, m+0.25, x)
# 44 and 48: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((44, 11), (48, 0)):
    e.line(m, x, m+0.25, x)
# 88 and 103: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((88.5, 0), (103.25, 11)):
    e.line(m, x, m+0.25, x)
# 102: keep the left hand up from the flick to the next hold while the
# right follows the long note.
e.line(102.5, 0, 102.75, 0)
guard(e.c)
save_c2s(e.c.sort(), sys.argv[2], 164, level=30)
