"""Blessing MASTER"""
from song import *
e = start()

# m40: Keep the source lifts on the original hits and releases.
e.air(40, 12, 'AIR')
e.air(40.0625, 7, 'AIR')

# m6.4375: carry the lifts across the gap to the next keys.
e.kind(6.4375, 12, 'CHR')
e.line(6.4375, 12, 6.75, 7)
e.kind(8.4375, 4, 'CHR')
e.line(8.4375, 4, 8.6875, 3)
save(e, 50, 27)
