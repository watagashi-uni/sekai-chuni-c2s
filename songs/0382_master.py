"""心拍ペアリング MASTER"""
from song import *
e = start()
# 15.75 and 34.875: two strips end together in a side flick with a beat
# of nothing after it. Both hands stay up; the left one comes down
# first, the right one 1/16 later.
e.line(15.75, 1, 15.9375, 6)
e.line(15.75, 8, 16, 13)
e.line(34.875, 6, 35.125, 6)
e.line(34.875, 13, 35.1875, 9)
# 41.75: one wide gold key ends the bridge and the next pair is more
# than a bar away. One line as wide as the key, up to that pair; both
# keys of the pair are gold, so the hands can come down from anywhere.
e.line(41.75, 8, 43)
e.kind(43, 1, 'CHR')

# 3.5: lift on the right while the left traces the loop.
# Come down on the broad head and follow it to the left.
e.line(3.5, 12, 3.75, 8)
save(e, 382, 28)
