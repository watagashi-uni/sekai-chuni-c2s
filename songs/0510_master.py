"""失敗作少女 MASTER"""
from song import *
from draft import path
e = start()
e.c.lines.clear()
# 8 and 37: follow the floor turns and the opposite outward
# strokes. Only the first one has an actual side lift.
e.cut(8.75, 0)
e.cut(9, 0)
e.slide((8.75, 0, 4), (8.875, 5, 4), (9, 0, 4), air='AUL')
for m, x, y in ((37.125, 7, 12), (37.375, 5, 0)):
    e.cut(m, x)
    e.cut(m+.125, y)
    e.slide((m, x, 4), (m+.05, x+(2 if x == 7 else -2), 4), (m+.125, y, 4))

# 12: four separate strikes shrink into alternating strips.
# Keep the true rests and their curved tapers, bringing the
# inner edges back to the centre to separate the next head.
def edge(right, t, x, w, show):
    cut = 3*(w-3)/8
    return t, round(x+(cut if right else 0), 3), round(w-cut, 3), show


for arm in e.c.longs:
    if e.t(12.5) <= arm.tick < e.t(12.75):
        right = arm.points[0][1] > 0
        arm.points = [edge(right, *p) for p in arm.points]
        arm.ex = True

# 16: stay down through the original two flashing guides.
# Their pulses are steps, the genuine double up stays at 17.
e.clear(16.875, 17.01)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(16.8125):
        arm = e.long(16.6875, 0 if g.points[1][1] < 8 else 11)
        for t, x, w, _ in path(g)[1:]:
            visible = t % 24 == 0
            arm.points.append((t, round(x) if visible else x,
                               round(w) if visible else w, visible))
        arm.air = 'AIR'

# 17-20: carry the paired lifts to the next entrances.
# At 19 the full-width trace is already covered by both tips.
e.cut(19.375, 0)
for x, y in ((1, 5), (8, 9)):
    e.kind(18.75, x, 'CHR')
    e.line(18.75, x, 19 if x == 1 else 19.0625, y)
e.kind(20, 7, 'CHR')
e.line(20, 7, 20.5, 0)

# 18, 27 and 47: two moving arms from a common head.
# Use the two halves of each gold hit for these entries.
for m in (27, 27.25, 27.5):
    e.cut(m, 5)
for arm in e.c.longs:
    if arm.tick in (e.t(18), e.t(27), e.t(27.25), e.t(27.5), e.t(47)):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True),
                          (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True
for x, y in ((3, 5), (9, 8)):
    e.kind(17.75, x, 'CHR')
    e.line(17.75, x, 18, y)

# 25 and 47: short taps go straight into the silent holds.
# The adjacent quick swipes at 23, 33 and 35 have no hold.
for base in (25, 47):
    for gap, x, y in ((.625, 5, 0), (.75, 7, 11), (.875, 5, 0)):
        m = base+gap
        n = e.note(m, x)
        e.clear(m, m+1/32, ('FLK',))
        e.cut(m, x)
        arm = e.long(m+1/32, y)
        arm.kind = 'SLD'
        arm.points.insert(0, (n.tick, n.cell, n.width, True))

# 43-45: the first hand stays down across the speed jump.
# The centre lifts once at the start. After the long
# return the other arm joins for the converging curves.
e.clear(43, 45.5)
e.add('CHR', 43, 7, 2, air='AIR')
e.slide((43, 0, 5), (43.4375, 0, 5), (43.75, 11, 5),
        (44, 11, 5), (44.4375, 11, 5), (44.75, 0, 5),
        (45, 0, 5), ex=True)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(45):
        points = path(g)
        if points[0][1] == 0:
            e.long(43, 0).points.extend(points[1:])
        else:
            e.c.longs.append(Long('SLD', points, ex=True))

# 1, 3 and 24: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((1, 11, 9), (3, 0, 3), (24.5, 11, 11)):
    e.line(m, x, m+0.125, y)
# 6 and 8: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((6, 11), (8, 0)):
    e.line(m, x, m+0.125, x)
# 21 and 24: carry the left-hand slide releases to the next slides
# while the right hand takes the long notes.
for m in (21.125, 24):
    e.line(m, 0, m+0.125, 0)
# 32: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(32.125, 0, 32.3125, 4)
# 48 and 53-59: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((48, 0, 0), (53.5, 0, 0), (54, 12, 11), (55.5, 12, 11), (56, 0, 0), (57.5, 0, 0),
                (58, 12, 11), (59.5, 12, 11)):
    e.line(m, x, m+0.125, y)
# 60: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(60, 0, 60.125, 0)
save(e, 510, 29)
