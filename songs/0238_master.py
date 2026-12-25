"""ブラック★ロックシューター MASTER"""
from song import *
e = start()

# m70.75: Keep the source lifts on the original hits and releases.
e.air(70.75, 11, 'AIR')

# m24: carry the lifts across the gap to the next keys.
e.kind(24, 0, 'CHR')
e.line(24, 0, 24.25, 0)
e.kind(24, 12, 'CHR')
e.line(24, 12, 24.25, 7)
e.line(28, 0, 28.25, 0)
e.line(28, 12, 28.25, 12)
e.line(65, 0, 65.25, 0)
e.line(65, 12, 65.25, 12)
e.line(69, 0, 69.25, 5)
e.line(69, 12, 69.25, 12)
save(e, 238, 27)
