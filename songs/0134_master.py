"""テレキャスタービーボーイ MASTER"""
from song import *
e = start()
# 18 and 22: the inner and outer flicks come from the same
# hand; the opposite hand starts the short arc. 48-49: alternate
# hands through the widening swipes and the last reversal.
for m, x, way in ((18, 5, 'AUL'), (22, 7, 'AUR'), (48.5, 7, 'AUR'),
                  (48.6875, 5, 'AUL'), (49+47/64, 7, 'AUR')):
    e.air(m, x, way)

# 47: the nearby landing is 82 ms behind the curving tip.
e.kind(47.6875, 5, 'CHR')

# 5-8: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x in ((5, 0), (6, 12), (7, 0), (8, 12)):
    e.line(m, x, m+0.375, x)
# 54 and 58: alternate the flicks over the rests, starting on the left.
for m, x, y in ((54.875, 0, 0), (58.875, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 134, 29)
