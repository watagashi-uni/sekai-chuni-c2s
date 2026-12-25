"""独りんぼエンヴィー MASTER"""
from song import *
e = start()

# m29.625: Keep the source lifts on the original hits and releases.
e.air(29.625, 0, 'AUL')
e.air(31.625, 0, 'AUL')
e.air(33.625, 11, 'AUR')
e.air(36.125, 12, 'AIR')

# m17.5: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(17.5, 0, 'CHR')
e.line(17.5, 0, 17.75, 3)
e.kind(17.5, 5, 'CHR')
e.line(17.5, 5, 17.75, 11)
e.kind(25.5, 5, 'CHR')
e.line(25.5, 5, 25.75, 3)
e.kind(25.5, 13, 'CHR')
e.line(25.5, 13, 25.75, 8)
e.line(27.5, 0, 27.75)
e.line(27.5, 8, 27.75)
save(e, 74, 26)
