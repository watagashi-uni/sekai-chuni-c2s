"""ウミユリ海底譚 MASTER"""
from song import *
e = start()

# 29 and 45: both hands go up from the two halves of the field and
# nothing is played for half a second. Stay in the air until the next
# keys; the wide hold at 29.25 is a landing too.
e.long(29.25, 8).ex = True
for m, x, y in ((29, 0, 0), (29, 8, 8), (45.75, 0, 0), (45.75, 8, 11)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
save(e, 75, 28)
