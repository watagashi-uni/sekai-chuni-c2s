"""恋は戦争 MASTER"""
from song import *
e = start()

# m98-102: the left trace moves to the centre and stays there
# for 29 pulses. The right hand still flicks out at the start.
e.kind(98, 0, 'CHR')
e.follow(98, 0)

# m8: carry the lifts across the gap to the next keys.
e.line(8, 0, 8.5, 0)
e.line(8, 8, 8.5, 8)
e.line(35, 4, 35.5, 0)
e.line(35, 8, 35.5, 12)
save(e, 365, 27)
