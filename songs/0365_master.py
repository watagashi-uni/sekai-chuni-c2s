"""恋は戦争 MASTER"""
from song import *
e = start()

# m98-102: the left trace moves to the centre and stays there
# for 29 pulses. The right hand still flicks out at the start.
e.kind(98, 0, 'CHR')
e.follow(98, 0)
save(e, 365, 27)
