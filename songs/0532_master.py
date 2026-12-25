"""レイヤーノート MASTER"""
from song import *
e = start()
e.flow()

# m6.5: carry the lifts across the gap to the next keys.
e.kind(6.5, 12, 'CHR')
e.line(6.5, 12, 6.625, 9)
e.kind(8.5, 1, 'CHR')
e.line(8.5, 1, 8.625, 4)
save(e, 532, 27)
