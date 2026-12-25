"""トリノコシティ MASTER"""
from song import *
e = start()

# m34.875: Keep the source lifts on the original hits and releases.
e.air(34.875, 12, 'AUR')

# m7.625: carry the lifts across the gap to the next keys.
e.line(7.625, 0, 7.875, 0)
e.line(7.625, 11, 7.875, 11)
e.kind(9.625, 0, 'CHR')
e.line(9.625, 0, 9.875, 5)
e.kind(9.625, 7, 'CHR')
e.line(9.625, 7, 9.875, 12)
e.line(13.625, 0, 13.875, 4)
e.line(13.625, 7, 13.875, 8)
e.kind(17.625, 5, 'CHR')
e.line(17.625, 5, 17.875, 0)
e.kind(17.625, 12, 'CHR')
e.line(17.625, 12, 17.875, 7)
e.line(21.625, 5, 21.875, 4)
e.line(21.625, 12, 21.875, 8)
save(e, 242, 27)
