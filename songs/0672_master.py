"""ハウトゥー世界征服 MASTER"""
from song import *
e = start()
# m0.375: follow the guide on the floor from the non-flick head.
e.ground()

# m9: slide in from the left tap as the previous hand lifts.
e.carry(9, 0, (9 + 3/384, 1, 6), (9 + 6/384, 3, 5))
# m36: only the left key flicks. The right tap follows the
# guide into the middle while the left hand plays the taps.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(36)]
e.air(36, 5, 'AUL')
e.add('TAP', 36, 11, 5)
e.follow(36, 11)

# m46.625: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(46.625, 0, 46.875, 5)
e.kind(46.625, 9, 'CHR')
e.line(46.625, 9, 46.875, 11)
e.kind(47.625, 0, 'CHR')
e.line(47.625, 0, 47.875, 4)
e.line(47.625, 9, 47.875)
e.line(59.75, 0, 60, 0)
e.line(59.75, 8, 60, 11)

# 14, 46 and 47: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((14.25, 11, 11), (14.5, 0, 0), (14.75, 11, 11), (46, 9, 11), (47, 0, 0)):
    e.line(m, x, m+0.25, y)
# 38: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(38, 0, 38.25, 0)
# 41 and 49: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((41.9375, 8, 12), (49.9375, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 56 and 62: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((56, 9, 12), (62, 0, 0)):
    e.line(m, x, m+0.25, y)

# 33.75: the final guide curves out of the last tap to an
# up on the left. Hand the shaking strip to the right at 34.
e.guide_up(33.75, 4, 34)

# 9.25-10: enter each arc from its own edge tap. The previous hand
# lifts out at the other edge.
for m, x, y in ((9.25, 11, 8), (9.5, 0, 3), (9.75, 11, 8)):
    e.lead_in(m, x, 6, y)
save(e, 672, 28)
