"""Shadow Shadow MASTER"""
from song import *
e = start()

# m18.5: carry the lifts across the gap to the next keys.
e.kind(18.5, 0, 'CHR')
e.line(18.5, 0, 18.875, 0)
e.kind(18.5, 11, 'CHR')
e.line(18.5, 11, 18.875, 11)
e.kind(26.5, 0, 'CHR')
e.line(26.5, 0, 26.875, 0)
e.kind(26.5, 11, 'CHR')
e.line(26.5, 11, 26.875, 12)
save(e, 476, 26)
