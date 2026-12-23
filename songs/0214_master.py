"""パレットには君がいっぱい MASTER"""
from song import *
e = start()
# 31, 35, 50 and 53: a double flick, then a stair of three that starts on
# one side and walks to the other. The near hand plays the first two, the
# far one stays up half a second and comes down on the third. In pairs
# with left and right exchanged. 30 and 34 begin alike but run on to the
# edge and strike it twice, which needs both hands: no line there.
for m, x, y in ((31.1875, 11, 8), (35.1875, 0, 4), (50.6875, 12, 8), (53.6875, 0, 4)):
    e.line(m, x, m+.25, y)
save(e, 214, 28)
