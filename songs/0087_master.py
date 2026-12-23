"""恋愛裁判 MASTER"""
from song import *
e = start()
# 12, 36 and 68: PJSK flicks every one of these. The hands
# take turns, so each has 0.22 s or more for its next one.
for m, x in ((12.625, 11), (36, 13), (68.375, 7), (68.875, 7)):
    e.air(m, x, 'AUL' if m == 68.375 else 'AUR')
e.long(36.125, 1).air = 'AUL'

# 45-51: the outside hand is flicked up twice, a quarter
# apart, while the other one slides out and back. It stays up
# in between and lifts again off the second one.
for m, x in ((45.625, 13), (46.625, 1), (47.625, 13), (49.625, 13), (50.625, 1), (51.625, 13)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, x)
save(e, 87, 28)
