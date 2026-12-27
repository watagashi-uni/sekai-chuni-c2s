"""花結び MASTER"""
from song import *
e = start()
# 68: a gold tap drags its guide over the field and flicks
# out at the far side: not a lift, one sweep on the ground.
e.c.lines.clear()
e.cut(68.5, 0)
e.cut(68.75, 13)
e.slide((68.5, 0, 5), (68.5625, 3, 5), (68.6875, 8, 5), (68.75, 11, 5), ex=True, air='AUR')

# Nearly every short guide here is one quick swipe: a tap or
# the end of a slide, then a trace six ticks further on.
# Swipe the way the guide goes, gold traces as well.
for g in e.source.longs:
    if g.kind != 'GUIDE' or g.last-g.tick > 48: continue
    way = g.points[-1][1]+g.points[-1][2]/2-g.points[0][1]-g.points[0][2]/2
    for q in e.source.notes:
        if not q.trace or not g.tick < q.tick <= g.last: continue
        x, w = g.at(q.tick)
        if abs(x+w/2-q.cell-q.width/2) > 1: continue
        for n in e.c.notes:
            if abs(n.tick-q.tick) <= 1 and n.kind in ('FLK', 'CHR') and abs(n.cell+n.width/2-q.cell-q.width/2) < 1:
                n.kind, n.flick = 'FLK', 'R' if way > 0 else 'L'
# Off the end of a slide only the keys beside it are left.
for m, x, y, w in ((33.75, 9, 8, 4), (43.25, 2, 1, 4), (43.75, 13, 11, 4), (44.25, 8, 8, 3),
                   (44.75, 7, 5, 3), (61.75, 5, 4, 3), (71.25, 14, 13, 3), (71.75, 1, 0, 3),
                   (72.25, 8, 7, 4), (72.75, 7, 5, 4)):
    e.place(m+1/64, x, y, w)

# 9-15 and 37-38: a tap and the slide it is swept into, six
# ticks later. The strike is the head, the slide goes on.
for m, x, y in ((9.875, 10, 11), (10.75, 7, 9), (11.875, 4, 1), (12.75, 7, 1), (14.75, 1, 3),
                (15.875, 7, 9), (37.875, 5, 0), (38, 8, 11)):
    n = e.note(m, x)
    e.c.notes.remove(n)
    arm = e.long(m+1/64, y)
    arm.points.insert(0, (n.tick, n.cell, n.width, True))
    arm.ex = n.kind == 'CHR'

# 33 and 61: the end of a slide is swept through one trace
# into the next one. Same hand, never up.
for m, x, y, z in ((33.875, 1, 3, 5), (61.875, 12, 8, 5)):
    e.clear(m+1/64, m+1/32+1/384, keys=(3, 13))
    arm, on = e.long(m, x, end=True), e.long(m+1/32, z)
    arm.points += [(e.t(m+1/64), y, 5, False), *on.points]
    arm.air = on.air
    e.c.longs.remove(on)
# 65: flicked sideways along a guide on the ground: a swipe
# that goes on through the traces, not a lift.
for m in (65.25, 65.5):
    e.air(m, 6, '')

# 32, 49, 58 and 77: one accent opens both arms. A half of
# it is the head of each.
for m in (32, 49, 58, 77):
    e.cut(m, 7)
    arms = [l for l in e.c.longs if l.tick == e.t(m)]
    # the side where they are first apart, 32 where they end
    arms.sort(key=lambda l: (lambda p: p[0]+p[1]/2)(l.at(e.t(m+(1 if m == 32 else 1/16 if m == 58 else .5)))))
    x, w = (5, 3) if m == 58 else (0, 8)
    for i, arm in enumerate(arms):
        arm.points[:1] = [(arm.tick, x+i*w, w, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 44 and 72: as at 43 and 71 one hand is flicked up off its
# half of the accent, and the other one opens the slide.
for m, right in ((44, True), (44.5, False), (72, False), (72.5, True)):
    e.clear(m, m+.003, ('FLK',))
    e.add('CHR', m, 8 if right else 0, 8, air='AIR')
    arm = e.long(m, 6 if right else 9)
    arm.points[0] = (arm.tick, 4 if right else 8, 4, True)
    arm.ex = True
# The lifted hand stays up over the partner's slide until the
# tap at its end.
for m, x, y in ((43, 9, 12), (43.5, 1, 1), (44, 9, 10), (44.5, 1, 4),
                (71, 1, 1), (71.5, 9, 12), (72, 1, 5), (72.5, 9, 8)):
    e.line(m, x, m+.25, y)

# 67: the four unjudged wings at the crossing last 11 ticks
# a stroke: too short to be seen as a drawing, left out.

# 8: carry the left slide release outwards to the next tap.
e.line(8.75, 1, 9, 0)
# 10: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(10.75, 0, 11, 3)
# 25: carry the right flick straight up to the next tap.
e.line(25, 11, 25.25, 11)
# 45 and 73: hold both slide releases up to the next chord.
for m in (45.375, 73.375):
    e.line(m, 0, m+0.375, 0)
    e.line(m, 8, m+0.375, 9)
# 46, 47, 55 and 75: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((46.75, 0, 0), (47.25, 0, 1), (47.75, 11, 8), (55, 0, 0), (75.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 53: hold both slide releases up to the next chord.
e.line(53, 0, 53.25, 5)
e.line(53, 8, 53.25, 11)
save(e, 695, 29)
