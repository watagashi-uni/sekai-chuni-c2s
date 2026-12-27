"""PERFECT GREEN。 MASTER"""
from song import *
from draft import path, span
e = start()

# 28-37: taps with a trace four ticks later, beside them, on a
# short guide: both hands strike and brush the way it points.
for g in e.source.longs:
    if g.kind != 'GUIDE' or not e.t(28) < g.tick < e.t(38) or g.last-g.tick > 5: continue
    x, w = span(*g.points[-1][1:3])
    e.add('FLK', g.last/384, x, w, flick='R' if g.points[-1][1] > g.points[0][1] else 'L')
# 36: the same into the middle, from the right edge.
e.note(36+1/48, 9).flick = 'L'

# 30.125: the head of no length is the head of the strip that
# grows out of it, not a tap on top of it. The strip grows in
# steps, a step at each trace: the taps of the other hand are
# struck right beside it, so it may not lean over them early.
e.cut(30.125, 2)
arm = e.long(30.125, 2)
steps = [g for g in e.source.longs if g.kind == 'HLD' and e.t(30.125) <= g.tick < e.t(30.625) and g.last > g.tick and g.points[0][1] == 0]
arm.points = [z for g in steps for x, w in [span(*g.points[0][1:3])] for z in ((g.tick, x, w, True), (g.last-2, x, w, False))]+[
    p for p in arm.points if p[0] >= e.t(30.625)]

# 9-19: one hand keeps the strip, the other is flicked up into
# a rest of half a second and comes down on its next key. 12,
# 13 and 15 off taps, 16 and 18 off the short holds.
for m, x, m2, x2 in ((9.375, 1, 9.625, 2), (12.5, 1, 12.75, 5), (13.375, 1, 13.625, 1), (15.375, 8, 15.625, 13),
                     (16.25, 1, 16.5, 1), (16.75, 1, 17, 1), (18.25, 13, 18.5, 13), (18.75, 13, 19, 14)):
    for at, key in ((m, x), (m2, x2)):   # gold at both ends
        long = next((l for l in e.c.longs if l.tick == e.t(at) and l.points[0][1] <= key < sum(l.points[0][1:3])), None)
        if long: long.ex = True
        elif not any(l.last == e.t(at) and l.points[-1][1] <= key < sum(l.points[-1][1:3]) and l.air for l in e.c.longs): e.kind(at, key, 'CHR')
    e.line(m, x, m2, x2)

# 26: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(26.75, 0, 27, 0)
# 29: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x, y in ((29.625, 11, 8), (29.875, 0, 4)):
    e.line(m, x, m+0.125, y)
# 30 and 38: carry the right slide releases across the gaps to the next
# taps.
for m, x, y in ((30, 8, 12), (38.75, 12, 7)):
    e.line(m, x, m+0.125, y)
# 36 and 37: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((36.25, 0, None), (36.25, 8, 12), (37.25, 1, 0), (37.25, 9, None)):
    e.line(m, x, m+0.125, y)
# 38: carry the left flick inwards to the next tap.
e.line(38.875, 1, 39, 4)

# 11.25: the right tap leads to a dot and an up while
# the left strip keeps pulsing. Mark the dot and return
# the raised right hand to the following side tap.
e.guide_up(11.25, 7, 11.375, via=(11.3125,))
e.line(11.375, 12, 11.625, 11)

# 17.75: the right hand lifts over the wide strip and lands on the
# short hold. At 19.75 and 20.75 alternate the returns to the edge
# while the opposite fingers keep both strips. Stay on the right at
# 21.75 as the left lifts and both strips open.
for m, x, y in ((17.75, 12, 12), (19.75, 3, 1), (20.75, 12, 13), (21.75, 3, None)):
    f = e.note(m, x, ('FLK',))
    f.kind, f.flick = 'CHR', ''
    if y is None: f.air = 'AIR'
    else: e.line(m, x, m+.25, y)
save(e, 769, 29)
