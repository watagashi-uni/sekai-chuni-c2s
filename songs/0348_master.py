"""悪徳のジャッジメント MASTER"""
from song import *
e = start()
# 0-3: one wide gold key a bar, flicked up, and nothing else. The hand
# stays up over the empty bar and comes down on the next one.
for m in (0, 1, 2):
    e.line(m, 8, m+1, 8)
# 32 and 45: the music stops and leaves two full-width accents half a
# bar apart. The wide key is flicked, that hand stays up until its next
# key and the other one plays the plain gold key.
e.line(32, 12, 32.5, 12)
e.line(32.5, 1, 33, 6)
e.line(45, 1, 45.5, 1)
e.line(45.5, 12, 46, 13)
# 33: the line narrows to the key it lands on instead of staying 11 wide.
l = next(l for l in e.c.lines if l.points[0][0] == e.t(32.5))
l.points[-1] = (e.t(33), 5, 4, *l.points[-1][3:])
save(e, 348, 28)
