"""魔法少女幸福論 MASTER"""
from song import *
e = start()

# 16, 20, 28, 30: the two plain traces run from the edge
# towards the middle. Point both steps along the same swipe.
for m, way in ((16.375, 'R'), (20.375, 'L'), (28.375, 'L'), (30.375, 'R')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m+.125): n.flick = way

# 18-26, 42, 46 and 68: the tap and the strip 6-8 ticks later
# are one gesture across a short guide. Start on the tap, reach
# the old head on its beat and keep the original release and lift.
for m, key, land in ((18.875, 8, 13), (19.75, 5, 1), (22.875, 6, 1),
                     (26.875, 6, 1), (42.25, 8, 13), (46, 8, 13),
                     (46.25, 6, 1), (68.5, 7, 12)):
    g = next(g for g in e.source.longs if g.kind == 'GUIDE' and g.tick == e.t(m))
    n = e.note(m, key)
    l = e.long(g.last/384, land)
    e.c.notes.remove(n)
    l.ex = n.kind == 'CHR'
    l.kind = 'SLD'
    l.points.insert(0, (n.tick, n.cell, n.width, True))

# 43.75-44 and 57.69-58: the wide closing hit can go to
# the left, leaving the preceding right up free.
e.air(43.875, 12)
e.air(57.9375, 12, 'AUR')

# 49.75, 84.75 and 90.75: a centre up sends both hands to
# the edges in 42 ms. Lift on the way out rather than before
# the four flicks. Only the latter two pairs flick both tips.
for m in (49.75, 84.75, 90.75):
    e.air(m, 8, '')
    if m == 49.75: e.air(m + 1/32, 2)
    else:
        e.air(m + 1/32, 2, 'AUL')
        e.air(m + 1/32, 13, 'AUR')

# 51-52: the left strip continues through the slowing fan.
# Give the actual gold attack to the free right hand. Keep the
# two sides centred and narrow to the up trace without retapping.
e.place(51, 8, 4, 12)
for i in range(1, 5): e.cut(51 + i/4, 7)
l = e.long(50.5, 1)
l.points[-1] = (e.t(51), 0, 4, True)
l.points.extend([(e.t(51) + 2, 0, 16, False), (e.t(51.25), 1, 14, True),
                 (e.t(51.5), 2.5, 11, False), (e.t(51.75), 4, 8, True),
                 (e.t(52), 5, 6, True)])
l.air = 'AIR'

# 55.75: gold taps and stationary quarter guides with an up
# trace on each end. Hold both outer keys and lift together.
for x in (0, 12):
    e.cut(55.75, x)
    e.cut(56, x)
    e.hold(55.75, 56, x, 4, ex=True, air='AIR')

# 73: a single gold hit starts the two headless strips.
# Keep all the side changes without putting a third hit on top.
e.cut(73, 8)
for l in e.c.longs:
    if l.tick == e.t(73): l.ex = True

# 85-86, 91-93: the critical trace only six ticks after the
# hit brushes out to one side. Keep the opposite short hold.
for m, x, way in ((85.875, 11, 'R'), (86.125, 4, 'L'), (91.875, 4, 'L'),
                  (92.125, 11, 'R'), (92.875, 4, 'L'), (93.125, 11, 'R')):
    n = e.note(m + 1/64, x)
    n.kind, n.flick = 'FLK', way

# 16 and 20: alternate the flicks over the rests, starting on the left.
for m, x, y in ((16, 0, 4), (20, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 33 and 44: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x in ((33.25, 11), (33.5, 0), (44.875, 0)):
    e.line(m, x, m+0.25, x)
# 46: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(46.25, 9, 46.4375, 7)
# 48 and 83: carry the paired flicks over the gap to the two new heads.
for m in (48, 83):
    e.line(m, 0, m+0.25, 0)
    e.line(m, 8, m+0.25, 11)
# 67: hold both flicks up to the next chord.
e.line(67, 0, 67.25, 0)
e.line(67, 8, 67.25, 8)
# 86: carry the right flick straight up to the next tap.
e.line(86.5, 8, 86.75, 11)
# 92: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(92.5, 11, 92.75, 8)
save(e, 715, 31)
