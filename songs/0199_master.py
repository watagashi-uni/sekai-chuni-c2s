"""ゴーストルール MASTER"""
from song import *
e = start()
# 4-7: preserve the repeated lateral jumps. The hand on the outside
# is free for the accents between them.
# 98, 102, 106 and 110: the quarter-length slides widen and step in
# or out of the centre. Each lift belongs to the hand leaving its end.
# At 99.5, 103.5, 107.5 and 111.5 the next lift is on the other side.
save(e, 199, 33)
