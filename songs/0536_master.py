"""Fire◎Flower (Rerec) MASTER"""
from song import *
from draft import path, trail
e = start()
e.c.lines.clear()
e.c.crushes.clear()

# 1-3: one long arm and a shorter traced arc. Follow the
# original curved entrances and keep the tip at 3 down.
e.clear(1, 4, ('FLK', 'CHR'))
for g in e.source.longs:
    if g.kind != 'GUIDE' or g.tick >= e.t(4):
        continue
    pts = path(g)
    if g.tick < e.t(2):
        arm = Long('SLD', [(e.t(1), 8, 3, True)], ex=True)
        e.c.longs.append(arm)
    else:
        arm = e.long(1, 0)
    for t, x, w, show in pts:
        if t % 384 == 144:
            x, w, show = round(x), 3, True
        arm.points.append((t, x, w, show))

# 7-9: two guides meet. The right hand moves back out.
# The two small pickups enter stationary guides and then
# expand into the genuine side lifts as the scroll slows.
e.cut(7, 11)
e.slide((7, 11, 2), (7.5, 8, 3))
e.clear(8, 9.01)
for m, x, w, way in ((8, 5, 3, 'AUL'), (8.5, 12, 3, 'AUR')):
    g = next(l for l in e.source.longs if l.kind == 'GUIDE'
             and e.t(m) < l.tick < e.t(m+.05))
    points = [(e.t(m), x, w, True)]+path(g)
    t, a, b, _ = points[2]
    points[2] = (t, a, b, True)
    e.c.longs.append(Long('SLD', points, ex=True, air=way))

# 9 and 54: the stairs run straight left, with no extra
# strike in the middle. Restore the side up on each end.
for m, x, w, d in ((9.75, 11, 5, .25), (54.0625, 8, 8, .1875)):
    e.drop(m, x)
    y = x//2
    e.slide((m, x, w), (m+d*(x-y)/x, y, w), (m+d, 0, w),
            ex=True, air='AUL')

# 21 and 23: continue the narrowing tips to the outside
# instead of rubbing against the opposite tap.
for m, x, mid, y in ((21, 3, 0, 0), (23, 7, 12, 13)):
    e.clear(m+.25, m+.51, keys=(0, 5) if m == 21 else (9, 16))
    arm = e.long(m+.125, x, end=True)
    arm.points.extend([(e.t(m+.375), mid, 4, True), (e.t(m+.5), y, 3, True)])

# 25: protect the adjacent strike from a wide middle tap.
e.kind(25.3125, 9, 'CHR')

# 28-37: the raised hand lands beside the opposite arc.
e.line(28.75, 5, 29.125, 12)
e.line(30.75, 0, 31.25, 0)
for x, y in ((0, 0), (12, 11)):
    e.kind(37.625, x, 'CHR')
    e.long(38, y).ex = True
    e.line(37.625, x, 38, y)

# 34-38: the taps move directly into trace-headed arms.
# The two keys of the inward pair meet only after they start.
for m, x, y in ((34.375, 7, 12), (34.625, 5, 0),
                (36.375, 5, 0), (36.625, 7, 12),
                (38.375, 12, 7), (38.625, 0, 5)):
    n = e.note(m, x)
    e.cut(m, x)
    e.clear(m+1/64, m+1/32)
    arm = e.long(m+1/32, y)
    arm.ex = n.kind == 'CHR'
    arm.points.insert(0, (n.tick, n.cell, n.width, True))
# 40: split the common head before the two original loops.
for arm in e.c.longs:
    if arm.tick == e.t(40.25):
        arm.points[:1] = [(arm.tick, 5 if arm.points[1][1] < 5 else 8, 3, True),
                          (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 43: a quick pair of traces is one uninterrupted left
# swipe. No new tap is required on the second panel.
e.cut(43+1/64, 3)
e.add('FLK', 43+1/64, 3, 2, flick='L')

# 43-44: press the centre through the visual shake and lift
# at the actual accent. Redraw the short fireworks at 44,
# the inner flares at 54 and the two outgoing trails at 70.
# None of those flashes require additional attacks.
e.clear(43.5, 44.26)
e.hold(43.5, 44.25, 7, 2, ex=True, air='AIR')
for g in e.source.longs:
    if g.head or g.end:
        continue
    if (e.t(43.5) <= g.tick < e.t(45) or e.t(54.6) < g.tick < e.t(54.7)
            or g.tick >= e.t(70)):
        if g.tick == g.last:
            x = g.points[0][1]
            e.crush(g.tick/384, (g.tick+1)/384, round(x), 1, height=1,
                    color='YEL' if g.ex else 'GRY')
        else:
            e.c.crushes.extend(trail(g))

# 45, 47, 49 and 53: a fast free pair remains a swipe.
# The answering stroke instead enters the sustained notes
# from the original hits, without another head on the tips.
origins = {45: ((5, 3, 0), (8, 3, 12)), 47: ((0, 4, 5), (7, 4, 12)),
           49: ((5, 4, 0), (12, 4, 7)), 53: ((5, 3, 0), (8, 3, 12))}
for m, strokes in origins.items():
    e.clear(m+.625, m+.66)
    for x, w, y in strokes:
        arm = e.long(m+.65625, y)
        arm.points.insert(0, (e.t(m+.625), x, w, True))
        arm.ex = m in (45, 53) or (m == 47 and x == 0) or (m == 49 and x == 12)
for m, way in ((47.375, 'R'), (49.375, 'L')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m+1/32):
            n.flick = way

# 47, 49 and 52: take the new branch on the outgoing side
# of the full overlap. The rest of each crossing is unchanged.
for m, x, y in ((47, 9, 9), (49, 0, 4), (52.5, 4, 9)):
    arm = e.long(m, x)
    arm.points[:1] = [(arm.tick, y, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True

# 55-61: enter each traced arm from its own real tap.
for m, x, y in ((55.625, 5, 0), (57.625, 5, 12),
                (61.5, 11, 5), (61.75, 0, 5)):
    n = e.note(m, x)
    e.cut(m, x)
    e.clear(m+1/64, m+1/32)
    arm = e.long(m+1/32, y)
    arm.ex = True
    arm.points.insert(0, (n.tick, n.cell, n.width, True))

# 64 and 66: one hand flicks inwards while the other keeps
# moving along the curve. Recover the missing second trace.
for m, x, y, z, w, way in ((64.5, 11, 9, 8, 5, 'R'), (66.5, 0, 3, 5, 8, 'L')):
    e.cut(m, x)
    e.cut(m+1/64, y)
    arm = e.long(m+1/32, z)
    arm.points.insert(0, (e.t(m), x, 5, True))
    e.note(m+1/64, 12-y).flick = way
    e.add('FLK', m+1/32, w, 3, flick=way)

# 12: hold both slide releases up to the next chord.
e.line(12, 0, 12.25, 0)
e.line(12, 12, 12.25, 7)
# 34 and 54: hold both slide releases through the rest. Only the side
# with a new hit needs to land.
for m, x, y in ((34.875, 0, 0), (34.875, 9, None), (54.75, 0, 0), (54.75, 8, None)):
    e.line(m, x, m+0.25, y)
# 40, 41 and 45: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((40, 0, 5), (40, 9, 8), (41, 0, 0), (41, 8, 11), (45.875, 0, 5), (45.875, 8, 11)):
    e.line(m, x, m+0.25, y)
# 47: hold both slide releases up to the next chord.
e.line(47.875, 0, 48.125, 0)
e.line(47.875, 8, 48.125, 7)
# 54: carry the left slide release straight up to the next slide.
e.line(54.25, 0, 54.5, 0)
save(e, 536, 29)
