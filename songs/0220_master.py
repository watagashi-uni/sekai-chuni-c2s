"""ドーナツホール 2024 MASTER"""
from song import *
e = start()
# 0-8: the opening double up stays above the two outer keys.
# Repeat only on the incoming side of each later pickup. The
# last right-hand up in 8 leads into a real slide head.
for m, x, b in ((.625, 1, 1), (.625, 13, 1), (2.625, 1, 3),
                (4.5, 13, 5), (6.625, 1, 7)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, x)
e.kind(8.5, 12, 'CHR')
e.long(8.875, 12).ex = True
e.line(8.5, 12, 8.875)
save(e, 220, 29)
