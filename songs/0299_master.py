"""エゴイスト MASTER"""
from song import *
e = start()
# m33-39. The separate growing taps meet the moving edge of
# each strip. Keep the wide lobes and the gold accents.
# m53.5 and 61.5. Keep the two hits just clear of the bends.
# m76-79. These are ground hits between real full-width ups
# as close as 250 ms apart. One hand has the smaller notes and
# the other returns for each up. Keep both rhythms intact.
# m104. The little 32nd runs are individual taps.

# 50, 84 and 92: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((50, 12), (84.25, 0), (92.25, 12)):
    e.line(m, x, m+0.25, x)
# 52 and 60: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((52.75, 4, 0), (60.75, 8, 12)):
    e.line(m, x, m+0.25, y)
# 56, 58, 64, 80 and 88: sustain the slide releases over the long notes
# on the other side. Land on the next hit for that hand.
for m, x in ((56.5, 0), (58, 0), (64.5, 12), (80.25, 11), (88.25, 0)):
    e.line(m, x, m+0.25, x)
# 70: both hands rise on the chord. Land the right on the slide and let
# the left finish in the air.
e.line(70.75, 0, 71)
e.line(70.75, 8, 71, 13)
# 84 and 92: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((84.5, 12), (92.5, 0)):
    e.line(m, x, m+0.25, x)
save(e, 299, 31)
