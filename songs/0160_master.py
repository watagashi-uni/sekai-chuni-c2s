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

# m15: the single gold up has the same break as the double
# at m63. Match its length, leaving half a bar to return.
e.line(15, 7, 16)

# 28: the paired lifts lead to a single wide hit. Keep both hands up to
# that beat.
e.line(28.5, 0, 29)
e.line(28.5, 12, 29, 12)
# 37 and 38: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((37, 0), (38, 11)):
    e.line(m, x, m+0.25, x)
# 49-61: hold both slide releases up to the next chord.
for m, x, y in ((49.5, 5, 0), (49.5, 12, 7), (51.5, 5, 0), (51.5, 12, 12), (53.5, 4, 5),
                (53.5, 12, 12), (55.5, 4, 0), (55.5, 12, 12), (57.5, 4, 4), (57.5, 11, 12),
                (59.5, 4, 0), (59.5, 11, 8), (61.5, 4, 0), (61.5, 8, 8)):
    e.line(m, x, m+0.25, y)
save(e, 160, 31)
