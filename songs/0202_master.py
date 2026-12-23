"""Q MASTER"""
from song import *
e = start()
# 20.875: the phrase breaks off on a double flick outwards and nothing
# comes for a beat and a half. Up with both hands, down on the wide pair.
e.line(20.875, 0, 21.625, 0)
e.line(20.875, 12, 21.625, 8)

# 36 and 44: half-field strips with an empty beat between them. At 36 one side
# at a time ends in a flick, at 44 both do. The flicked hand stays up for
# the empty beat and comes down on its next strip.
e.line(36.125, 8, 36.375, 8)
e.line(36.625, 0, 36.875, 0)
for m in (44.125, 44.625):
    for x in (0, 8):
        e.line(m, x, m+.25, x)
save(e, 202, 28)
