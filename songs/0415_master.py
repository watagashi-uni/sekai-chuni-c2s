"""ラッキー☆オーブ MASTER"""
from song import *
e = start()

# 26, 28 and 30: every tap of the climb is flicked outwards, 0.24 s
# apart in one hand while the other taps along. The draft kept one of them.
e.air(26.125, 8, 'AUR'); e.air(26.25, 10, 'AUR')
e.air(28.5, 4, 'AUL')
e.air(30.5, 6, 'AUL'); e.air(30.5, 13, 'AUR')

# 14 and 56 (mirrored) and 34: both strips end on a flick and nothing
# is struck before the next pair, one to each hand.
e.line(14, 2, 14.25, 6); e.line(14, 8, 14.25, 13)
e.line(56, 6, 56.25, 2); e.line(56, 13, 56.25, 8)
e.line(34, 2, 34.375, 2); e.line(34, 7, 34.375, 7)
save(e, 415, 28)
