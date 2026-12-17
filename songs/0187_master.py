"""ロウワー MASTER"""
from song import *
e = start()
# m10, 12, 14 and 50-56. One hand has the wide intervening
# taps. The other gets four flicks 227 ms apart. Lift on two
# and four for a regular 455 ms pulse, retaining all ground
# hits as the narrower notes move across the field.
for m, key, direction in ((10, 8, 'R'), (12, 7, 'L'), (14, 3, 'L'),
                          (50, 10, 'R'), (52, 4, 'L'),
                          (54, 10, 'R'), (56, 4, 'L')):
    e.air(m+17/24, key, 'AU'+direction)

# m24. The opening gold is full width. The five following
# pairs are 24ths on exactly the same keys. Alternate red
# and gold on the two halves, freeing left for the staircase.
for i in range(5):
    e.place(24+i/8+2/24, 4, 0, 8)
    e.place(24+(i+1)/8, 12, 8, 8)

# m39. The two close pairs of ups move in opposite directions
# with a different hand for each lift. Keep all four.
save(e, 187, 31)
