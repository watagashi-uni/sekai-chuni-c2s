"""スノーマン MASTER"""
from song import *
e = start()
# 5 and 8: the left up comes inward, then the two outer
# accents return to the middle in the order of the taps.
e.kind(5.75, 0, 'CHR')
e.line(5.75, 0, 6, 5)
e.line(8, 0, 8.1875, 4)
e.line(8, 12, 8.25, 8)
# 10: lift to the returning left arc; 25: follow the raised
# inner tip back out while the other curve ends on the right.
e.long(10.1875, 4).ex = True
e.line(10, 0, 10.1875, 4)
e.line(25.75, 7, 26, 0)
# 35: keep the left accent over the stationary tap. At 70
# only the last of the widening ups rings over the rest.
e.kind(35, 0, 'CHR')
e.line(35, 0, 35.25, 0)
e.line(70, 0, 70.1875)
e.line(72, 0, 72.1875, 5)
save(e, 343, 29)
