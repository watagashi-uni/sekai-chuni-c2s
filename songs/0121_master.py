"""ロミオとシンデレラ MASTER"""
from song import *
e = start()
# 8: the intro ends on a full-width pair, flicked up, and then there
# is a whole empty bar. Both hands stay up and land on the gold pair
# that opens the verse.
e.line(8, 0, 9, 0)
e.line(8, 8, 9, 12)

# 3: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(3, 12, 3.25, 12)
# 3, 52, 54, 60 and 62: sustain the flicks over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((3.375, 0), (52.375, 0), (54, 12), (60.375, 12), (62, 0)):
    e.line(m, x, m+0.25, x)
save(e, 121, 28)
