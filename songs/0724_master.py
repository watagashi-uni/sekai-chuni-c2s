"""ハオ MASTER"""
from song import *
e = start()

# 13 and 17: two arcs meet corner to corner in the middle, each a
# strike of its own, for one hand after the other. A pause of two
# ticks behind the second head keeps them two.
for m, x in ((13.75, 5), (17.75, 8)):
    arm = e.long(m, x)
    arm.points.insert(1, (arm.tick+2, *arm.points[0][1:3], False))

# 20, 21, 31 and 57: both halves of a ring leave one head in the
# middle. Give each hand its half of it.
for m in (20.5, 21.5, 31, 57):
    for arm in [l for l in e.c.longs if l.tick == e.t(m) and l.points[0][1] == 5]:
        right = arm.points[1][1] > 5
        arm.points[:1] = [(arm.tick, 8 if right else 5, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 35, 37, 39, 61, 69, 77 and 85: a gold tap in the middle, then
# short holds that begin with traces, joined by more traces 20 ms
# apart. No hand is lifted: both glide out to the edges, in again
# and out. Two SLIDEs from the halves of the tap, with a step
# wherever PJSK stops or goes on.
C, D = 1/32, 9/32
OUT = [(0, 'in'), (C, 'out'), (.25, 'out')]
BACK = [(D, 'in'), (.5, 'in')]
AGAIN = [(.5+C, 'out'), (.75, 'out')]
for m, way, lift in ((35, OUT+BACK+AGAIN, True), (37.5, OUT, True), (39.5, OUT, True),
                     (61, OUT+BACK+AGAIN, True), (69, OUT+BACK, False),
                     (77, OUT+BACK, False), (85, OUT+BACK+AGAIN, True)):
    end = m+way[-1][0]
    e.clear(m, end+1/384, ('TAP', 'CHR'))
    e.c.longs = [l for l in e.c.longs if not (e.t(m) < l.tick < e.t(end) and l.kind == 'HLD')]
    for near, far, right in ((5, 0, False), (8, 11, True)):
        pts = [(m+d, *((near, 3) if at == 'in' else (far, 5))) for d, at in way]
        if m == 35 and right: pts[-1] = (35.625, 11, 5)   # this side lets go first
        e.slide(*pts, ex=True, air='AIR' if lift else '')
# 69 and 77: the last two pairs of traces are swept outwards.
for m in (69.5, 77.5):
    e.place(m+1/64, 3, 3, 2)
    e.place(m+1/64, 12, 11, 2)

# 62-65: under the ups of the other hand, the arm steps to and fro
# between two places in the same manner, from its gold tap into the
# last curve. The gold tap at 65 is the other hand's.
STEPS = [(0, 0), (C, 1), (.25, 1), (D, 0), (.375, 0), (.375+C, 1), (.625, 1), (.625+C, 0), (.75, 0), (.75+C, 1)]
for m, last, x, places, tail in ((62, 63.5, 0, ((0, 5), (4, 5)), 63.40625), (64, 65, 11, ((11, 5), (7, 5)), 65)):
    end = e.t(tail)
    pts = [(e.t(m+d), *places[k], True) for d, k in STEPS]
    if m == 62:
        pts += [(e.t(63+d), *places[k], True) for d, k in ((0, 1), (C, 0), (.125, 0), (.125+C, 1), (.375, 1))]
    else: pts[-1:] = [(e.t(64.75+C), 5, 6, True)]
    arm = e.long(tail, 2 if m == 62 else 7)
    e.cut(m, x)
    e.c.notes = [n for n in e.c.notes if not (e.t(m) < n.tick < end and n.kind == 'CHR'
                 and (n.tick % 48 == 6 or n.tick % 48 == 54))]
    e.c.longs = [l for l in e.c.longs if not (l.kind == 'HLD' and e.t(m) < l.tick < end)]
    arm.points[:0] = pts
    arm.ex = True

# 44: the gold tap strikes the start of the right arm of the ring,
# the left one goes on from the curve. A half for the new head.
arm = next(l for l in e.c.longs if l.tick == e.t(44) and l.points[2][1] > 5)
arm.points[:1] = [(arm.tick, 8, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]

# 39, 61 and 85: both hands are up for the last beat before the
# downbeat. 40-42: the short phrases each end on one up.
for m, x, y in ((39.75, 0, 0), (39.75, 11, 12), (40.5, 8, 8), (41.5, 8, 7), (42.5, 4, 0),
                (61.75, 0, 0), (61.75, 11, 12), (85.75, 0, 0), (85.75, 11, 12)):
    if m in (41.5, 42.5): e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 87: the scroll stops three times on the last wide hold, for the
# character "hao" (good) to be read. Write its strokes in black.
for g in e.source.longs:
    if not e.t(87.2) < g.tick < e.t(87.75) or g.points[0][2] > 12: continue
    if g.kind == 'HLD':
        t, x, w, _ = g.points[0]
        e.draw((t/384, x+.3), ((t+1)/384, x+w-.3), color='BLK')
        continue
    e.draw(*((t/384, x+w/2) for t, x, w, _ in g.points), color='BLK')

# 2: keep the left hand up from the flick to the next slide while the
# right takes the two taps.
e.line(2, 0, 2.375, 0)
# 28, 32, 54, 58 and 66: sustain the flicks over the long notes on the
# other side. Land on the next slide for that hand.
for m, x in ((28, 0), (32, 11), (54, 11), (58, 0), (66, 0)):
    e.line(m, x, m+0.25, x)
# 28 and 32: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((28.25, 11, 11), (28.5, 0, 0), (32.25, 0, 0), (32.5, 11, 12)):
    e.line(m, x, m+0.25, y)
# 35: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(35.75, 0, 36, 0)
# 54-59: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((54.25, 0, 0), (54.5, 11, 12), (55.125, 0, 0), (58.25, 11, 11), (58.5, 0, 0),
                (59.125, 11, 11)):
    e.line(m, x, m+0.25, y)
# 66 and 67: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((66.25, 11), (66.5, 0), (67.125, 11)):
    e.line(m, x, m+0.25, x)
save(e, 724, 29)
