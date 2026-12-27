"""Flyway APPEND"""
from song import *
e = start()
# 35.5: two more broad slides open from the middle, over the four that are held. The left one has no
# head and no end in PJSK and became a drawing: it is the mirror of the right one, a hand each. The
# critical trace flicked up where they all end: the two hands lift from them.
e.c.crushes = [z for z in e.c.crushes if not e.t(35.49) <= z.tick <= e.t(36.01)]
right = e.long(35.5, 8)
left = Long('SLD', [right.points[0]] + [(t, 16 - c - w, w, shown) for t, c, w, shown in right.points[1:]], ex=True)
right.ex = True; e.c.longs.append(left); right.air = left.air = 'AIR'
e.cut(36, 8)
# 49.5-50, 59: slides that shake from side to side every 6 to 8 ticks: effects, kept as PJSK draws them
# 50.5: the guide only leads the hand from the slide's end over the three notes: not drawn
e.c.crushes = [z for z in e.c.crushes if not e.t(50.49) <= z.tick < e.t(50.8)]

# 24: the right hold opens into a single left swipe. The nine
# traces move a lane at a time, with no reason to re-press the strip.
e.swipe(24 + 268/384, 12, 'L')

# 5, 7, 19 and 58: alternate the flicks, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((5, 8, 13), (7, 3, 0), (19, 12, 12), (58.5, 1, 3)):
    e.line(m, x, m+0.25, y)
# 50: keep the left hand up from the slide release to the next tap
# while the right plays the run.
e.line(50.5, 0, 50+11/12, 0)
# 59: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(59, 3, 59.5, 0)
# 69 and 71: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((69, 11, 12), (71, 1, 1)):
    e.line(m, x, m+0.5, y)
# 85 and 86: the paired flicks lead to a single wide hit. Keep both
# hands up to that beat.
e.land_pair(85, 0, 8, 85.25, 1)
e.land_pair(86, 0, 8, 86.25, 1)

# 25: the leftward stroke crosses the near edge of the new
# centre strip on its way out. Keep the head on the downbeat.
e.long(25, 4).ex = True
save(e, 310, 30)
