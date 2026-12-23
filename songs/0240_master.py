"""踊れオーケストラ MASTER"""
from song import *
e = start()
# 37.5: the third wide pair is flicked outwards and nothing follows for
# two beats. Both hands stay up and land on the two strips at 38.
e.line(37.5, 0, 38, 5)
e.line(37.5, 9, 38, 12)
# 27.5: the right hand ends its staircase in a flick at the edge. The
# left one takes both keys at 27.75, so it stays up until its next key.
e.line(27.5, 13, 28, 12)
save(e, 240, 28)
