"""ロミオとシンデレラ MASTER"""
from song import *
e = start()
# 8: the intro ends on a full-width pair, flicked up, and then there
# is a whole empty bar. Both hands stay up and land on the gold pair
# that opens the verse.
e.line(8, 0, 9, 0)
e.line(8, 8, 9, 12)
save(e, 121, 28)
