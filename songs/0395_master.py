"""サマータイムレコード MASTER"""
from song import *
e = start()

# One hand is on a slide, the other was flicked outwards and has
# half a second to itself: it stays up until its next key.
e.line(26.375, 2, 26.75, 6)
e.line(42.375, 13, 42.75, 13)
e.line(50.375, 2, 50.75, 2)
e.line(86.375, 8, 86.75, 13)
save(e, 395, 28)
