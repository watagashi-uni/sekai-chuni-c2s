"""SAIRAI MASTER"""
from song import *
e = start()

# m15: carry the lifts across the gap to the next keys.
e.line(15, 4, 15.125, 4)
e.kind(16.5, 4, 'CHR')
e.line(16.5, 4, 16.625, 4)
e.kind(18, 4, 'CHR')
e.line(18, 4, 18.125, 4)
e.kind(19.5, 0, 'CHR')
e.line(19.5, 0, 19.625, 0)
save(e, 747, 27)
