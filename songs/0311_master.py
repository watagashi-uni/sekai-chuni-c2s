"""夜明けと蛍 MASTER"""
from song import *
e = start()

# m5.5: carry the lifts across the gap to the next keys.
e.line(5.5, 5, 5.625, 4)
e.kind(5.5, 12, 'CHR')
e.line(5.5, 12, 5.625, 12)
e.kind(5.75, 0, 'CHR')
e.line(5.75, 0, 5.875, 5)
e.kind(5.75, 7, 'CHR')
e.line(5.75, 7, 5.875, 12)
e.kind(16.75, 0, 'CHR')
e.line(16.75, 0, 16.875, 5)
e.kind(16.75, 11, 'CHR')
e.line(16.75, 11, 16.875, 12)
e.line(19.75, 8, 19.875, 9)
save(e, 311, 26)
