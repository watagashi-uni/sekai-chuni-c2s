"""六兆年と一夜物語 MASTER"""
from song import *
e = start()
# 43 and 67: one hand follows the zigzag. The other swipes back and
# forth every 161 ms. Keep all four directions on the ground, then lift
# both hands on the fifth stroke as the zigzag ends.
for m, cells, ways in ((43, (5, 0), 'LR'), (67, (7, 12), 'RL')):
    for i in range(4):
        n = e.note(m + i/8, cells[i % 2], ('TAP',))
        n.kind, n.flick = 'FLK', ways[i % 2]

# 45 and 53: keep the abrupt steps and each new head of the short slides.
# 91-92: three full-width pairs frame rolls of three taps 81 ms apart.
# Leave the gold accents on the ground and lift on each closing flick,
# left, right, left, so both hands can alternate through the roll.
for m, direction in ((91, 'AUL'), (91.375, 'AUR'), (91.75, 'AUL')):
    e.air(m, 8, '')
    e.air(m + .25, 8, direction)

# 92.125: the right hand lifts while the left takes the short hold.
# Its release at 92.25 and the final left flick are only 161 ms apart.
# Keep both hits and the last double lift.
save(e, 135, 35)
