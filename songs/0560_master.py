"""アイリッド MASTER"""
from song import *
from draft import trail
e = start()
e.c.lines.clear()

# 4 and 60: lift the sweeping hand on all three consecutive
# accents. The other hand keeps the wide offbeat taps.
for m, x, way in ((4.625, 5, 'AUL'), (4.75, 4, 'AUL'),
                  (60.75, 5, 'AUR'), (60.875, 7, 'AUR')):
    e.air(m, x, way)

# 11: the second arm is an unplayed mirror inside the real
# curve. Draw it without a second head. Restore the actual up.
g = next(g for g in e.source.longs if g.tick == e.t(11+17/24))
e.drop(11+17/24, 7)
e.c.crushes.extend(trail(g))
e.long(11.5, 7).air = 'AIR'

# 12, 20 and 31: use the open half of the crossing to take
# a fresh arm without flattening the moving ribbon underneath.
for arm in e.c.longs:
    if arm.tick == e.t(12.75):
        x = 5 if arm.points[-1][1] == 0 else 8
    elif arm.tick == e.t(20.75):
        x = 8
    elif arm.tick == e.t(31):
        x = 5
    else:
        continue
    arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True

# 14-16 and 53: the tap and trace head are only 20 ms
# apart. Start on the beat, keeping the original pulses.
for m, x, y in ((14.875, 4, 7), (15.375, 5, 0), (16.375, 5, 8), (53.5, 3, 0)):
    n = e.note(m, x)
    e.cut(m, x)
    arm = e.long(m+1/96, y)
    arm.kind = 'SLD'
    arm.points.insert(0, (n.tick, n.cell, n.width, True))

# 21 and 47: the first trace sits on a played arm and the
# second fan starts in its middle. Flick only the exposed
# pairs with the free hand, in their direction of travel.
for m, x, way in ((21.375, 5, 'R'), (21.875, 5, 'L'),
                  (47.375, 5, 'L'), (47.875, 3, 'R')):
    e.cut(m, x)
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m+1/48) and n.kind == 'FLK':
            n.flick = way

# 21: give the narrow outward sweep an extra panel at the
# seam. A fingertip can be past the first flick in one frame.
e.note(21.375+1/96, 10).width = 5

# 23-24 and 49-50: the parallel lifts have time to reach
# the next chord. Leave the quick inward flicks intact.
e.kind(23.375, 5, 'CHR')
e.line(23.375, 5, 23.625, 5)
for x, y in ((4, 4), (8, 9)):
    e.kind(49.375, x, 'CHR')
    e.line(49.375, x, 49.625, y)

# 24-26 and 50-52: follow each outward attack into its own
# trace-headed curve. Keep the initial side change in the
# ground motion, saving the lift for the real release.
for m, x, y, d in ((24.75, 4, 0, 3), (25, 4, 12, 3),
                    (25.375, 5, 0, 2), (25.875, 7, 12, 2),
                    (50.75, 0, 12, 3), (51, 4, 0, 3),
                    (51.375, 3, 11, 2), (51.875, 5, 0, 2)):
    n = e.note(m, x)
    e.cut(m, x)
    arm = e.long(m+d/96, y)
    arm.kind = 'SLD'
    arm.ex = n.kind == 'CHR'
    if m == 50.75:
        n.cell, n.width = 5, 7
    if m == 51:
        n.width = 7
    arm.points.insert(0, (n.tick, n.cell, n.width, True))

# 39-42: one hand rests on the repeated panel and moves in
# the pauses. The partner keeps its separate short curved hits.
e.clear(39, 43, ('FLK',))
for m, xs in ((39, (0, 0, 4, 4, 0, 0, 4, 4)),
              (41, (7, 7, 13, 13, 9, 9, 13, 13))):
    e.cut(m, xs[0])
    e.slide(*((m+i/4, x, 3) for i, x in enumerate(xs)))

# 43-45: return from each tip without an isolated rub where
# the guide ends. The opposite hand keeps tapping.
for m, x, y in ((43, 7, 7), (43.5, 0, 0), (44, 7, 7),
                (44.5, 13, 13), (45, 3, 3), (45.5, 5, 5)):
    n = e.note(m+5/24, y)
    e.cut(m+5/24, y)
    e.long(m, x).points.append((n.tick, n.cell, n.width, True))

# 55: sweep left along the straight guide into the up.
e.cut(55.75, 12)
e.cut(56, 0)
e.slide((55.75, 12, 4), (55+5/6, 8, 4), (55+11/12, 4, 4),
        (56, 0, 4), ex=True, air='AUL')
save(e, 560, 29)
