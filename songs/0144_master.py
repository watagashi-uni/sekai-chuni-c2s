"""アイノマテリアル MASTER"""
from song import *
e = start()

# m9.375: carry the lifts across the gap to the next keys.
e.kind(9.375, 4, 'CHR')
e.line(9.375, 4, 9.625, 0)
e.kind(9.375, 8, 'CHR')
e.line(9.375, 8, 9.625, 7)
e.kind(13.375, 0, 'CHR')
e.line(13.375, 0, 13.625, 5)
e.kind(13.375, 12, 'CHR')
e.line(13.375, 12, 13.625, 12)
e.kind(35.375, 4, 'CHR')
e.line(35.375, 4, 35.625, 5)
e.kind(35.375, 12, 'CHR')
e.line(35.375, 12, 35.625, 12)
e.kind(43.375, 0, 'CHR')
e.line(43.375, 0, 43.625, 0)
e.kind(43.375, 4, 'CHR')
e.line(43.375, 4, 43.625, 7)
save(e, 144, 27)
