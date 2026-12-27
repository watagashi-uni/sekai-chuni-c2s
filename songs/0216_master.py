"""ルカルカ★ナイトフィーバー MASTER"""
from song import *
e = start()
# 1, 49 and 77: hold the up over the rest after the centre
# strip opens out. Keep the separate attacks on the next beat.
for m in (1.75, 49.75, 77.75):
    e.line(m, 7, m+.25)
for m in (2, 78):
    e.kind(m, 7, 'CHR')

# 30 and 58: lift from the last of the widening accents into
# the new curved arm. 33, 53 and 61: lift both strips together.
for m, x in ((30, 8), (58, 6)):
    e.long(m+.25, x).ex = True
    e.line(m, x, m+.25, x)
for m in (33.75, 53.5, 61.75):
    for x in (1, 12):
        e.line(m, x, m+.25)
e.long(34, 10).ex = True
e.long(62, 1).ex = True

# 85: stay up on the left while the right hand follows the arc.
e.line(85.5, 1, 85.75, 1)

# 9: keep the left hand up from the slide release to the next tap while
# the right follows the long note.
e.line(9.75, 0, 10, 0)
# 85: carry the paired lifts over the gap to the two new heads.
e.line(85.75, 0, 86, 0)
e.line(85.75, 8, 86, 8)
save(e, 216, 29)
