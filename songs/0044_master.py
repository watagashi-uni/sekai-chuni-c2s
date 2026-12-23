"""Hand in Hand MASTER"""
from song import *
e = start()
# 15 and 59: both hands are flicked up on the same beat and
# nothing is played for a quarter: they stay up and come down
# together on the heads of the next phrase.
for m, x, y in ((15.75, 0, 5), (15.75, 12, 12), (59.75, 0, 0), (59.75, 12, 12)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
for m, x in ((16, 5), (60, 0), (60, 12)):
    e.long(m, x).ex = True
save(e, 44, 28)
