"""幕を下ろそう、パレードへ MASTER"""
from song import *
from draft import path, trail
e = start()

# 0-6: the three short initial holds flow straight into the trace
# staircases at reduced speed. Keep the real gaps between phrases.
for m, x in ((.75, 13), (3.5, 5), (4.25, 4)):
    e.long(m, x).kind = 'SLD'

# 6: carry the last step into the left arm of the fork. The second
# hand joins on the uncovered two keys of the trace. Keep the hidden
# centre controls separate so the two original releases read back.
step = e.long(5.75, 2)
left, right = sorted((l for l in e.c.longs if l.tick == e.t(6)), key=lambda l: -l.last)
left.points[:1] = step.points + [(e.t(6) + 2, 7, 2, False)]
e.c.longs.remove(step)
right.ex = True
t, x, w, _ = right.points[1]
right.points[1] = (t, x + .001, w - .001, False)

# 18, 30, 38: actual gold taps supply the missing heads. At 19 both
# arms meet on the same up trace. Lift once with no stacked flick.
for m, key in ((18.75, 1), (30.25, 1), (38.25, 13)):
    e.cut(m, key)
    e.long(m, key).ex = True
e.cut(19, 9)
e.long(18.75, 1).air = 'AIR'

# 27: the real left slide spreads into a panel. Only the lower branch
# runs to the trace. Draw the unjudged inner folds without extra heads.
e.drop(27.4375, 9)
for l in e.source.longs:
    if e.t(27.4375) <= l.tick < e.t(27.625) and l.last < e.t(27.625):
        e.c.crushes.extend(trail(l, color='BLK'))

# 30: two hands stay on the two panels. All four uprights and the
# horizontal flashes are decorations, including the two on the left.
e.c.longs = [l for l in e.c.longs if not e.t(30.25) < l.tick < e.t(30.5)]
e.c.crushes = [c for c in e.c.crushes if not e.t(30.25) <= c.tick < e.t(30.5)]
for l in e.source.longs:
    if e.t(30.25) <= l.tick < e.t(30.5) and l.ex:
        if l.points[0][2] == 16:
            e.draw((l.tick/384, 0), (l.tick/384, 16), color='BLK')
        else:
            e.c.crushes.extend(trail(l, color='BLK'))

# 44, 55, 59, 68: keep the up over the opposite held figure until
# the free hand lands again. Do not add lifts to any of the figures.
for m, x, end, key in ((44.4375, 6, 44.75, 1), (55.375, 6, 55.625, 0),
                       (59.375, 6, 59.625, 13), (68.4375, 2, 68.75, 1)):
    e.kind(m, x, 'CHR')
    e.line(m, x, end, key)

# 54: two real gold strikes converge on one shared trace. Both eased
# guides travel all the way in, so keep the missing right arm as well.
e.cut(54, 12)
e.long(54, 0).ex = True
g = next(l for l in e.source.longs if l.tick == e.t(54) and l.points[0][1] > 8)
e.c.longs.append(Long('SLD', path(g), ex=True))

# 10 and 47: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m, x, y in ((10.875, 8, 12), (47.375, 8, 8)):
    e.line(m, x, m+0.375, y)
# 14, 30 and 46: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((14.625, 8, 8), (30.75, 0, 4), (46.75, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 22: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(22.75, 8, 22.9375, 8)
# 23, 31 and 35: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((23, 0, 4), (31, 12, 8), (35.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 69: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(69.5, 0, 69.75, 3)
save(e, 718, 30)
