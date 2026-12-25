"""ハジメテノオト MASTER"""
from song import *
e = start()
# m52.4688: follow the guide on the floor from the non-flick head.
e.ground()

# m13.375: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(13.375, 13, 'CHR')
e.line(13.375, 13, 13.5)
e.kind(13.625, 8, 'CHR')
e.line(13.625, 8, 13.875, 8)
save(e, 470, 26)
