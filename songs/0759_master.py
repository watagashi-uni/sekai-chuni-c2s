"""ハナタバ MASTER"""
from song import *
e = start()

# m49: the three full-width strikes each cover the contraction
# to half width six ticks later. Keep three independent strikes.

# m17.5: carry the lifts across the gap to the next keys.
e.kind(17.5, 0, 'CHR')
e.line(17.5, 0, 17.75, 5)
e.kind(19.5, 8, 'CHR')
e.line(19.5, 8, 19.75, 11)
e.kind(21.5, 7, 'CHR')
e.line(21.5, 7, 21.75, 8)

# m25.875: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(25.875, 5, 'CHR')
e.kind(57.875, 9, 'CHR')

# 16, 22, 40 and 46: carry the left flicks across the gaps to the next
# taps.
for m, x, y in ((16.875, 0, 0), (22.875, 0, 5), (40.875, 0, 0), (46.875, 0, 0)):
    e.line(m, x, m+0.125, y)
# 27: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(27.5, 13, 27+17/24, 8)
# 36 and 38: hold both lifts up to the next chord.
for m, x, y in ((36.75, 0, 0), (36.75, 11, 12), (38.75, 0, 0), (38.75, 11, 7)):
    e.line(m, x, m+0.25, y)
# 41: sustain the central flick over the rest and land on the tap.
e.line(41.5, 4, 41.75, 5)

# 56-59: two pairs of arcs turn away from the middle.
# Attack the outer three keys of each new arc, keeping the other
# hand on the side of its next tap. Mirror the second pair.
for m, x in ((56.5, 9), (57, 4), (58.5, 4), (59, 9)):
    e.handoff(m, x, 3)

# 6-9 and 14: the narrow stationary guides lead directly
# from each tip to an up. Keep the release beat as a step.
# The other hand takes the short inward movements and taps.
for m, x in ((6, 1), (6.5, 12), (7, 1), (7.5, 12), (8, 1), (8.5, 12),
             (9, 1), (14, 7), (14.5, 7)):
    e.guide_up(m+.125, x, m+.25)
    guide, = [z for z in e.c.crushes if z.tick == e.t(m+.125)
              and not z.interval and z.duration == 48 and z.color == 'GRY']
    e.c.crushes.remove(guide)
# 11 and 13: mirror the four short holds on each side.
# Each hand has half a second between its own two lifts.
for m, keys in ((11, (11, 5, 8, 3)), (13, (3, 8, 5, 11))):
    for i, x in enumerate(keys):
        e.guide_up(m + 7/12 + i/8, x, m + 5/8 + i/8)

# 52.5-53: each edge tap sweeps in and flicks back out. Keep all four
# attacks alternating right and left.
for m, x, y in ((52.5, 11, 8), (52.625, 0, 3), (52.75, 11, 8), (52.875, 0, 3)):
    e.lead_in(m, x, 6, y)
save(e, 759, 28)
