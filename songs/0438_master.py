"""ハイドアンド・シーク MASTER"""
from song import *
e = start()

# m61.625: Keep the source lifts on the original hits and releases.
e.air(61.625, 4, 'AIR')

# m20: carry the lifts across the gap to the next keys.
e.line(20, 5, 20.25, 0)
e.line(20, 8, 20.25, 8)
e.line(20.5, 5, 20.75, 5)
e.line(20.5, 13, 20.75, 13)
e.line(21, 0, 21.25, 0)
e.line(21, 8, 21.25, 8)
e.line(22, 5, 22.25, 5)
e.line(22, 13, 22.25, 13)
save(e, 438, 27)
