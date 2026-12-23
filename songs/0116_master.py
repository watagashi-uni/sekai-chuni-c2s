"""アイディスマイル MASTER"""
from song import *
e = start()
# 11 and 26: the phrase ends in a double flick and the next one is
# up to a bar away. Both hands stay up and come down on it.
for m, x, end, y in ((11.25, 5, 12.125, 0), (11.25, 12, 12.125, 8),
                     (26.5, 5, 27.125, 0), (26.5, 8, 27.125, 12)):
    e.line(m, x, end, y)
# 61: the same, but the right hand has the next strip alone and the
# left one stays up until that strip has gone out and back.
e.line(61.5, 13, 61.875, 12)
e.line(61.5, 0, 62.5, 0)
save(e, 116, 28)
