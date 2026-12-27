"""レム MASTER"""
from song import *
e = start()
e.flow()

# m24: the two fast outward exits follow the short guides.
# Leave the final four ticks to the release on each side.
for m, x, direction in ((24, 10, 'AUR'), (24.25, 5, 'AUL')):
    e.cut(m, x)
    e.long(m - 4/384, x, end=True).air = direction

# m9.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.kind(9.75, 0, 'CHR')
e.line(9.75, 0, 9.875)
e.kind(9.75, 8, 'CHR')
e.line(9.75, 8, 9.875, 7)
e.line(10.75, 0, 10.9375)
e.line(10.75, 7, 10.9375, 7)
e.line(14.75, 0, 15, 0)
e.line(14.75, 7, 15, 7)

# 4 and 5: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((4.75, 11, 12), (5.75, 3, 0)):
    e.line(m, x, m+0.25, y)
# 18: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(18.25, 0, 18.4375, 3)
# 23: alternate the hold releases, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((23, 8), (23.5, 5)):
    e.line(m, x, m+0.1875, x)
# 25: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(25.6875, 12, 25.875, 8)

# 25.25: a single broad accent opens the outward pair.
# 26-26.5: the three hearts each start on two separate taps.
# Keep all six edges and the original folds inside the hearts.
e.taper(25.25, 7)
for m in (26, 26.25, 26.5):
    e.taper(m, 7)
    e.taper(m, 8)

# 14 and 16: each edge hit travels a key farther in. Follow each
# guide on to the stationary part of the short hold.
for i in range(3):
    e.lead_in(14+i/4, 12, 6, 9-i)
    e.lead_in(16+i/4, 0, 6, 3+i)
save(e, 765, 26)
