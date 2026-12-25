"""ラストラス MASTER"""
from song import *
e = start()

# m40.75: Keep the source lifts on the original hits and releases.
e.air(40.75, 5, 'AIR')
e.air(41.25, 5, 'AIR')

# m8: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(8, 4, 8.25, 4)
e.kind(8, 8, 'CHR')
e.line(8, 8, 8.25)
e.kind(10, 0, 'CHR')
e.line(10, 0, 10.1875, 5)
e.kind(10, 11, 'CHR')
e.line(10, 11, 10.1875)
e.kind(12, 0, 'CHR')
e.line(12, 0, 12.1875)
e.kind(12, 11, 'CHR')
e.line(12, 11, 12.1875, 7)
e.kind(14, 0, 'CHR')
e.line(14, 0, 14.1875, 5)
e.kind(14, 11, 'CHR')
e.line(14, 11, 14.1875)
save(e, 654, 28)
