"""世界の歩き方 MASTER"""
from song import *
e = start()
e.flow()

# m8.75: lift from the closing strip for the central up trace.
for m in (8.75,):
    e.cut(m, 7)
    e.long(m, 7, end=True).air = 'AIR'

# m42.375: Keep the source lifts on the original hits and releases.
e.air(42.375, 4, 'AIR')

# m18.75: carry the lifts across the gap to the next keys.
e.kind(18.75, 0, 'CHR')
e.line(18.75, 0, 19, 0)
e.kind(18.75, 5, 'CHR')
e.line(18.75, 5, 19, 8)
e.kind(31.75, 0, 'CHR')
e.line(31.75, 0, 32, 3)
e.kind(31.75, 9, 'CHR')
e.line(31.75, 9, 32, 11)
save(e, 739, 28)
