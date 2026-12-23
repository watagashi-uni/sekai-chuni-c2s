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
save(e, 10, 28)
