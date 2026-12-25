"""アストロノーツ MASTER"""
from song import *
e = start()
e.flow()

# m30.25: carry the lifts across the gap to the next keys.
e.kind(30.25, 3, 'CHR')
e.line(30.25, 3, 30.375, 1)
e.kind(30.25, 8, 'CHR')
e.line(30.25, 8, 30.375, 9)
save(e, 792, 25)
