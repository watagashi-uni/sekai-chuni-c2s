"""フィラメントフィーバー MASTER"""
from song import *
from draft import trail
e = start()
# 0-4: keep the opening pair pressed across the 10000x jump.
# The broad continuation joins the existing arm at the seam.
# 9: alternating hands strike the middle ups in the chords.
for m, x, air in ((9.125, 5, 'AUR'), (9.25, 5, 'AUL'), (9.375, 4, 'AUR')):
    e.air(m, x, air)

# 27: the silent stationary fill shares both ends with the
# actual waved slide. Trace its edges instead of adding a
# second head and obscuring the outward release.
for l in list(e.c.longs):
    if l.tick != e.t(27.5):
        continue
    if l.kind == 'HLD':
        e.c.longs.remove(l)
        e.c.crushes.extend(trail(l, color='BLK'))
    else:
        l.ex = True

# 37 and 41: the short holds open onto the first paired
# flick. Each hand then has 224 ms for its repeated accents.
e.line(37+5/24, 4, 37.5, 0)
e.line(37+5/24, 8, 37.5, 11)
for m, x in ((37.5, 0), (37.625, 3), (38, 3)):
    e.air(m, x, 'AUL')
for m, x in ((41.5, 5), (41.625, 8), (42, 8)):
    e.air(m, x, 'AUR')

# 43: the twelve unjudged pieces already draw the figure.
# Restore its paired outward up. 55-56: alternate hands on
# the two centre holds, then rise outward in three stages.
for x, air in ((0, 'AUL'), (8, 'AUR')):
    e.long(43.25, x, end=True).air = air
e.long(55.75, 5, end=True).air = 'AUR'
for x in (4, 8):
    e.long(56.5, x, end=True).air = 'AIR'
e.air(56.625, 3, 'AUL')
e.air(56.625, 9, 'AUR')

# 62: keep the centre up until the final pair of curves,
# after the tempo and scroll ramps have settled.
e.kind(62.875, 7, 'CHR')
e.line(62.875, 7, 63+1/6)
save(e, 397, 29)
