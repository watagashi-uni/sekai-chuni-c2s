"""ハッピーシンセサイザ MASTER"""
from song import *
e = start()
# 16, 20, 24 and 28: one hand flicks four beats of an eighth (236 ms)
# inwards while the other plays the sixteenths between them. Keep all
# four lifts, not only the last ones.
for m, x, air in ((16.5, 13, 'AUR'), (16.625, 11, 'AUR'),
                  (20.5, 0, 'AUL'), (20.625, 3, 'AUL'),
                  (24.5, 0, 'AUL'), (24.625, 3, 'AUL'),
                  (28.5, 12, 'AUR'), (28.625, 9, 'AUR'), (28.875, 4, 'AUR')):
    e.air(m, x, air)

# 37-42 and 62-63: the bar ends on one flick for each hand, 118 ms
# apart. The first hand stays up over the second and comes down on the
# gold key of the next bar.
for m, x, y in ((37, 8, 12), (38, 5, 0), (41, 0, 0), (42, 13, 12), (62, 0, 0), (63, 11, 12)):
    e.kind(m+13/16, x, 'CHR')
    e.line(m+13/16, x, m+1, y)

# 7-8 and 64-65: bring each raised hand back on its next hit after the
# gap.
for m, x, y in ((7.875, 4, 0), (8.875, 8, 13), (64.875, 8, 12), (65.125, 4, 0)):
    e.line(m, x, m+0.125, y)
# 9-12: alternate the flicks over the rests, starting on the right.
for m, x, y in ((9.875, 7, 8), (10.875, 5, 5), (11.875, 7, 8), (12.875, 5, 8)):
    e.line(m, x, m+0.125, y)
# 31 and 35: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((31.875, 12), (35.875, 0)):
    e.line(m, x, m+0.125, x)
# 32 and 36: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((32, 0), (32.125, 12), (32.25, 0), (36, 12), (36.125, 0), (36.25, 12)):
    e.line(m, x, m+0.125, x)
save(e, 10, 28)
