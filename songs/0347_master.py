"""円尾坂の仕立屋 MASTER"""
from song import *
e = start()
# 41.25: the strips end in a double lift before the fall that runs into
# the full-width key. Both hands stay up, the right one takes its first
# key and the left one the second.
e.line(41.25, 8, 41.5, 12)
e.line(41.25, 0, 41+9/16, 4)
# 71.5 and 74.5: the same strip and tap, mirrored, both flicked up at
# the end of the phrase. The next pair lies seven keys to the side, so
# both hands go over together.
e.line(71.5, 0, 71.75, 7)
e.line(71.5, 5, 71.75, 12)
e.line(74.5, 8, 74.75, 0)
e.line(74.5, 13, 74.75, 5)
save(e, 347, 28)
