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

# 13: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(13.375, 0, 13.625, 0)
# 20: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(20.5, 0, 20.75, 0)
# 29 and 76: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((29.5, 0), (76.75, 12)):
    e.line(m, x, m+0.25, x)
# 40 and 87: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((40, 11), (87.25, 0)):
    e.line(m, x, m+0.25, x)
# 91: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(91.5, 0, 91.75, 0)
save(e, 116, 28)
