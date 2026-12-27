"""erase or zero MASTER"""
from song import *
from draft import path
e = start()
# 3-5: the curve changes hands on 4, where the partner starts
# with its own strike. Keep the two tips a cell apart.
arm = e.long(3, 5)
arm.points[-1] = (arm.last, 4, 3, True)

# 5-6: both hands meet in the middle, slide out through the
# traces and rest on two holds whose heads are traces too.
# Nobody lifts: carry both arms through. The left one ends
# as they meet again, the right one stays for the single
# last hold and its up. The two never share a point.
e.clear(6.01, 6.3)
for m, x in ((6.03125, 0), (6.03125, 11), (6.28125, 5)):
    e.drop(m, x)
left, right = e.long(5, 0), e.long(5.5, 12)
left.points.extend((e.t(m), x, w, show) for m, x, w, show in (
    (6.03125, 0, 5, True), (6.25, 0, 5, False), (6.28125, 5, 3, True)))
right.points[-1] = (e.t(6)-1, 5, 6, False)
right.points.extend((e.t(m), x, w, show) for m, x, w, show in (
    (6.03125, 11, 5, True), (6.25, 11, 5, False), (6.28125, 5, 6, True), (6.5, 5, 6, True)))
right.air = 'AIR'
e.line(6.5, 5, 6.875, 8)

# 11-12: one gold strike opens both ways in the same manner.
# Each hand has half of it. They come together at the shake,
# which the right hand follows alone up to its lift.
e.cut(11, 5)
e.clear(11.01, 11.54)
left, right, shake = e.long(11.03125, 0), e.long(11.03125, 11), e.long(11.53125, 5)
left.points[:0] = [(e.t(11), 5, 3, True)]
right.points[:0] = [(e.t(11), 8, 3, True)]
left.points[-1] = (left.last, 0, 5, False)
right.points[-1] = (right.last, 11, 5, False)
left.points.append((shake.tick, 5, 3, True))
right.points.extend(shake.points)
left.ex = right.ex = True
right.air = shake.air
e.c.longs.remove(shake)
e.line(12.75, 5, 13, 7)

# 18: the left hand takes the gold strike over to the middle
# and back. Both short holds begin on traces along the way.
e.clear(18.26, 18.27)
e.clear(18.51, 18.52)
e.cut(18.25, 0)
for m, x in ((18.28125, 5), (18.53125, 0)):
    e.drop(m, x)
e.slide((18.25, 0, 4), (18.28125, 5, 4), (18.5, 5, 4, False),
        (18.53125, 0, 4), (18.75, 0, 4), ex=True)

# 19 and 27: the flicked hand waits in the air while the
# partner's slide crosses the field underneath.
e.line(19.375, 5, 19.75, 5)
e.line(27.375, 5, 27.75, 5)

# 25: a middle strike slides aside onto a hold with a trace
# head, first to the left, then to the right. The free hand
# keeps every tap in the middle.
for m, x in ((25, 0), (25.375, 11)):
    e.cut(m, 5)
    e.clear(m+.01, m+.02)
    arm = e.long(m+1/32, x)
    arm.kind = 'SLD'
    arm.points.insert(0, (e.t(m), 5, 6, True))

# 32 and 34: both tips lift apart and come down on the next
# beat together.
for m, a, b in ((32.25, 5, 12), (34.25, 0, 12)):
    e.line(m, 0, m+.25, a)
    e.line(m, 11, m+.25, b)

# 41 and 57: the second diagonal has its own strike, by the
# hand that has just tapped. PJSK's head is wide only on the
# line, the strip under it is four cells. Keep them apart.
for m, x, y, z in ((41, 11, 9, 4), (57, 0, 4, 8)):
    first, second = e.long(m, x), e.long(m+3/16, 6)
    end = first.last
    first.points[-1:] = [(end-2, *first.points[-1][1:3], False), (end, y, 3, True)]
    second.points = [p for p in second.points if p[0] > second.tick]
    second.points.insert(0, (e.t(m+3/16), z, 4, True))

# 49: two arms open from one middle head, a half for each.
for arm in e.c.longs:
    if arm.tick == e.t(49.5):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 54: plain strikes with slow traces along two crossing guides.
# Nothing is flicked. Both hands stay down and cross four
# times with a step on every trace. The middle one belongs
# to one of the two arms, so their points stay separate.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(54)]
for x in (0, 11):
    e.cut(54, x)
    e.cut(55, x)
way = ((0, 5), (3, 5), (5, 6), (8, 5), (11, 5))
for right in (False, True):
    points = []
    for i in range(17):
        j = i % 8 if i % 8 <= 4 else 8-i % 8
        if j == 2 and right:
            continue
        points.append((54+i/16, *way[4-j if right else j]))
    e.slide(*points, ex=True)

# 62: the other hand takes the taps between, so all four side
# flicks of the run are possible.
e.air(62.5, 0, 'AUL')
e.air(62.8125, 8, 'AUR')

# 63-64: the right strike runs along its guide to the left
# edge and slowly back, then flicks off the right edge. It is
# one stroke. Leave the first trace to it, not to the strip.
g = next(l for l in e.source.longs if l.kind == 'GUIDE' and l.tick == e.t(63.375))
e.cut(63.375, 11)
e.cut(63.5, 0)
e.cut(64.625, 11)
strip = e.long(63, 0)
strip.points = [p for p in strip.points if p[0] != e.t(63.4375)]
curve = [p for p in path(g) if e.t(63.5) < p[0] < e.t(64.6)]
e.c.longs.append(Long('SLD', [(e.t(63.375), 11, 5, True), (e.t(63.4375), 5, 6, True), (e.t(63.5), 0, 5, True),
                              *((t, x, w, False) for t, x, w, _ in curve), (e.t(64.625), 11, 5, True)], ex=True, air='AUR'))
e.line(64.625, 11, 65, 12)

# 33: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(33, 12, 33.1875, 9)
# 37: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x, y in ((37, 12, 11), (37.5, 0, 0)):
    e.line(m, x, m+0.1875, y)
# 42: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((42, 0), (42.25, 11), (42.5, 0)):
    e.line(m, x, m+0.25, x)
# 49: hold both slide releases up to the next chord.
e.line(49.1875, 0, 49.375, 0)
e.line(49.1875, 11, 49.375, 11)
# 49: bring both hands in from the outer flicks to the narrower chord.
e.line(49.6875, 0, 49.875, 3)
e.line(49.6875, 11, 49.875, 8)
save(e, 693, 29)
