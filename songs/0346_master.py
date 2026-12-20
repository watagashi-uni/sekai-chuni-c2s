"""嗚呼、素晴らしきニャン生 MASTER"""
from song import *
e = start()
# 5-11 and 33-39: the double up hangs for two thirds of a
# measure. Land one hand on the next curve and one on its tap.
for m, x, y, side in ((5, 11, 8, 8), (7, 9, 8, 0), (11, 9, 8, 8),
                      (33, 11, 7, 0), (35, 9, 9, 9), (39, 9, 7, 0)):
    b = m+2/3
    e.long(b, side).ex = True
    e.line(m, 0, b, 0)
    e.line(m, x, b, y)

# 27, 55 and 75: pairs of quick double flicks, 206 ms apart.
# Keep the first up of every pair on both hands, including the
# mirrored phrase in the middle and the outward ending at 115.
for m in (27, 75):
    e.air(m+1/6, 12, 'AUR')
    for x in (0, 7):
        e.air(m+2/3, x, 'AUL')
    for x in (1, 9):
        e.air(m+1+1/6, x, 'AUR')
e.air(55+1/6, 5, 'AUL')
for x in (4, 11):
    e.air(55+2/3, x, 'AUR')
for x in (0, 8):
    e.air(56+1/6, x, 'AUL')
e.air(115.25, 0, 'AUL')
e.air(115.25, 8, 'AUR')

# 41-59 and 87-104: the opposite hand plays in the gaps
# between the repeated slides. Retain their swung reattacks.
# 75: guard the full-width hit immediately after the shake.
e.kind(75, 0, 'CHR')
save(e, 346, 29)
