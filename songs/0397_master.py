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

# 35: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(35.5, 0, 35.75, 0)
# 36: keep both hands up from the slide releases to the next pair of
# hits.
e.line(36.25, 0, 36.5, 5)
e.line(36.25, 11, 36.5, 12)
# 45 and 49: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((45.75, 12), (49.75, 0)):
    e.line(m, x, m+0.25, x)
# 52: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(52.75, 9, 53, 12)
# 53: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(53, 0, 53.25, 0)
# 54: carry the paired slide releases over the gap to the two new
# heads.
e.line(54+5/24, 0, 54.375, 0)
e.line(54+5/24, 12, 54.375, 12)
save(e, 397, 29)
