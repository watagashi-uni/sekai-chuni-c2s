"""悪食娘コンチータ MASTER"""
from song import *
e = start()
# 5-6: the opposite hand starts each trill, then the lifted
# hand comes back inward. 7 and 11 reverse the lead beside
# a curve. Guard the new tap 94 ms after the bent tip.
for m, x, b, y in ((5.875, 0, 6.1875, 4), (6.375, 12, 6.6875, 8),
                   (7.875, 0, 8.125, 4), (11.875, 12, 12.125, 8)):
    e.kind(m, x, 'CHR')
    e.line(m, x, b, y)
e.kind(8.1875, 8, 'CHR')
e.kind(12.1875, 4, 'CHR')

# 39-48: stay up for the length of the other arm's slide.
# Both arms move left on 43. Keep the rapid shake at 62-64.
for m, x, y in ((39.875, 0, 0), (42.875, 5, 5),
                (43.875, 5, 0), (43.875, 12, 7), (47.875, 11, 12)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 64: a late three-panel hit at the left of the ending
# can brush the middle tap of the final three notes.
e.kind(64.5625, 5, 'CHR')

# 51: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(51.25, 11, 51.5, 11)
save(e, 349, 29)
