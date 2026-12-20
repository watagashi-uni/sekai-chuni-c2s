"""カトラリー MASTER"""
from song import *
e = start()
# 10, 11, 15 and 31: true reattacks follow moving ends after
# 93 ms. Guard each one, retaining the small gap before the head.
for m, x in ((10, 5), (10, 12), (11.375, 8), (31.625, 0)):
    e.kind(m, x, 'CHR')
e.long(15.375, 1).ex = True

# 26: an outer up lands on the next arc, the inside hand lifting
# off its tip at that moment. 27: both sides lift to the next chord.
for m, x, b in ((26, 12, 26+5/24), (26.5, 1, 26+17/24),
                (27.75, 6, 28), (27.75, 13, 28)):
    e.kind(m, x, 'CHR')
    if b != 28 or x == 13:
        e.long(b, x).ex = True
    e.line(m, x, b)

# 43: take the first wide flick right and the second left,
# 93 ms apart but on different hands.
e.air(43+17/24, 8, 'AUR')
save(e, 111, 29)
