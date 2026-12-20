"""Leia - Remind MASTER"""
from song import *
e = start()
# 7, 48, 76-79 and 90: the next hit is only 79 ms past the
# moving tip. Keep the beat as a gold strike at its true position.
for m, x in ((7.0625, 9), (48.3125, 12), (76.9375, 12),
             (77.1875, 0), (79.4375, 0), (90.3125, 9)):
    e.kind(m, x, 'CHR')

# 91: the left up returns to its own tap exactly as the long
# right arm releases. Stay aloft through that half bar.
e.kind(91, 2, 'CHR')
e.line(91, 2, 91.5, 2)
save(e, 85, 29)
