"""眠らせ姫からの贈り物 MASTER"""
from song import *
e = start()

# m44.375: Keep the source lifts on the original hits and releases.
e.air(44.375, 0, 'AIR')

# m24.75: carry the lifts across the gap to the next keys.
e.line(24.75, 5, 25, 0)
e.kind(24.75, 12, 'CHR')
e.line(24.75, 12, 25, 11)
e.kind(28.75, 0, 'CHR')
e.line(28.75, 0, 29, 0)
e.line(28.75, 7, 29, 11)
e.line(32.75, 0, 33, 0)
e.kind(32.75, 12, 'CHR')
e.line(32.75, 12, 33, 11)
save(e, 350, 27)
