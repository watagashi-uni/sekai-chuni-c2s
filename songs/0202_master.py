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

# 31: alternate the slide releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((31, 12, 8), (31.125, 4, 0), (31.25, 12, 12), (31.375, 4, 4), (31.5, 8, 12),
                (31.625, 0, 4)):
    e.line(m, x, m+0.125, y)
# 31 and 33: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((31.75, 8, 12), (31.875, 0, 0), (33, 0, 4), (33.125, 8, 12), (33.25, 0, 0),
                (33.375, 8, 8), (33.5, 4, 0), (33.625, 12, 8)):
    e.line(m, x, m+0.125, y)
# 33: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((33.75, 4, 0), (33.875, 12, 12)):
    e.line(m, x, m+0.125, y)
save(e, 202, 28)
