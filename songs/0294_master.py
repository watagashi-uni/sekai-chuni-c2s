"""それがあなたの幸せとしても MASTER"""
from song import *
e = start()

# m2: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(2, 7, 2.1875)
e.line(2, 13, 2.1875, 13)
e.line(6, 0, 6.1875)
e.line(6, 7, 6.1875, 8)
e.line(12.75, 0, 12.875, 0)
e.line(12.75, 12, 12.875, 12)
e.line(13.75, 0, 13.875, 4)
e.line(13.75, 12, 13.875)
save(e, 294, 26)
