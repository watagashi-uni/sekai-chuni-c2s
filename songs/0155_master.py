"""心拍数♯0822 MASTER"""
from song import *
e = start()

# m11.375: carry the lifts across the gap to the next keys.
e.kind(11.375, 5, 'CHR')
e.line(11.375, 5, 11.625, 4)
e.line(11.375, 13, 11.625, 12)
e.line(13.375, 0, 13.625, 0)
e.kind(13.375, 8, 'CHR')
e.line(13.375, 8, 13.625, 8)
e.kind(15.375, 3, 'CHR')
e.line(15.375, 3, 15.625, 4)
e.kind(15.375, 11, 'CHR')
e.line(15.375, 11, 15.625, 12)
e.line(17.375, 0, 17.625, 4)
e.line(17.375, 7, 17.625, 12)
e.line(19.375, 0, 19.625, 0)
e.line(19.375, 13, 19.625, 8)
save(e, 155, 27)
