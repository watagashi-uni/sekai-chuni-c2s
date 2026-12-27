"""Peaky Peaky MASTER"""
from song import *
e = start()
# 8.5: a double flick over the whole field, and the full-width key an
# empty beat later. Both hands stay up and land on their half of it.
e.line(8.5, 0, 8.75, 0)
e.line(8.5, 8, 8.75, 8)
# 23.75: the cross ends in a double lift before the next bar.
e.line(23.75, 0, 24, 0)
e.line(23.75, 12, 24, 5)
# 47.5 and its mirror image at 48.5: the last strip and the key beside it
# are flicked together, then a beat of rest. The other strip has just
# passed that key, so it is an ExTAP; the line has to start from one too.
e.kind(47.5, 7, 'CHR')
e.line(47.5, 7, 47.75, 0)
e.line(47.5, 12, 47.75, 12)
e.kind(48.5, 5, 'CHR')
e.line(48.5, 0, 48.75, 7)
e.line(48.5, 5, 48.75, 13)

# 10: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(10, 0, 10.1875, 4)
# 15: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(15, 12, 15.1875, 12)
save(e, 207, 28)
