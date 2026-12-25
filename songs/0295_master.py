"""フロート・プランナー MASTER"""
from song import *
e = start()

# m2.75: carry the lifts across the gap to the next keys.
e.kind(2.75, 5, 'CHR')
e.line(2.75, 5, 3, 0)
e.kind(2.75, 12, 'CHR')
e.line(2.75, 12, 3, 12)
e.line(4.25, 0, 4.5, 0)
e.kind(4.25, 7, 'CHR')
e.line(4.25, 7, 4.5, 11)
e.kind(6.75, 0, 'CHR')
e.line(6.75, 0, 7, 0)
e.kind(6.75, 7, 'CHR')
e.line(6.75, 7, 7, 12)
e.kind(8.25, 5, 'CHR')
e.line(8.25, 5, 8.5, 0)
e.line(8.25, 12, 8.5, 11)
save(e, 295, 27)
