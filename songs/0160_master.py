"""ショウタイム・ルーラー MASTER"""
from song import *
e = start()
# m1-8. The full-width swipes point right, then left. Keep
# their directions and the separate hits on each return.

# m63. Both outer keys lift together. Sustain the pair for
# the empty bar, leaving half a bar to return for the broad
# centre pickup. There are no further flicks for plates.
for k in (2, 14):
    e.kind(63, k, 'CHR')
    e.line(63, k, 64)

# m65 and 67. The short staircase is a single slide in
# the source. Keep the steps and the opposite hand's flick.
save(e, 160, 31)
