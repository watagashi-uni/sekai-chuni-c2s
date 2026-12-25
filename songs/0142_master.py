"""再生 MASTER"""
from song import *
e = start()

# m4: carry the lifts across the gap to the next keys.
e.line(4, 13, 4.25, 13)
e.kind(5, 4, 'CHR')
e.line(5, 4, 5.25, 0)
e.kind(8, 13, 'CHR')
e.line(8, 13, 8.25, 13)
e.kind(9, 0, 'CHR')
e.line(9, 0, 9.25, 0)
save(e, 142, 26)
