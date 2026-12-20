"""ロキ MASTER"""
from song import *
e = start()
# 24-25: the double up repeats a step to the left after 200 ms.
# Both hands are free after the zigzags. Keep both original pairs.
e.air(24.875, 12)

# 51: the intervening tap is on the right. Keep both left flicks.
e.air(51.75, 1, 'AUL')
save(e, 2, 29)
