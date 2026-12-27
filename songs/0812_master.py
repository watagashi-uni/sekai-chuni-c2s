"""星、ときどき光 MASTER"""
from song import *
e = start()
# 2, 4, 68 and 70: a gold tap runs along a short guide into a slide
# with a trace for a head. The finger never leaves: one slide.
for m, x in ((2.75, 1), (4.75, 14), (68.75, 14), (70.75, 1)):
    n, arm = e.note(m, x), e.long(m+1/64, 8)
    e.cut(m, x)
    arm.ex = True
    arm.points.insert(0, (n.tick, n.cell, n.width, True))

# 17: four traces, two keys apart and 62 ms each, go in and one step
# back to a side flick. The free hand follows them in one slide.
e.clear(17.62, 17.76, kinds=('FLK',))
e.slide((17.625, 0, 3), (17+2/3, 3, 3), (17+17/24, 5, 3), (17.75, 3, 3), ex=True, air='AUL')

# 25 and 58: two arms open from one tap, half of it for each hand.
# 33: here the tap is two keys wide. Both arms start on it as they
# are, and the tap under their heads goes.
for m, x, ex in ((25.5, 6, True), (58.5, 6, False)):
    e.cut(m, x)
    for arm in e.c.longs:
        if arm.tick == e.t(m):
            arm.points[:1] = [(arm.tick, 4 if arm.at(arm.last)[0] < 8 else 8, 4, True),
                              (arm.tick+2, *arm.at(arm.tick+2), False)]
            arm.ex = ex
e.cut(33.75, 7)

# 47 and 48: the slide shrinks to a point and bursts to half the field
# on a trace. The hand is still on it: the tail opens and takes that.
for m, x, y in ((47, 10, 0), (48, 4, 8)):
    e.cut(m+.5, y+4)
    arm, t = e.long(m, x), e.t(m+7/16)
    arm.points = [p for p in arm.points if p[0] < t] + [(t, *arm.at(t), False), (e.t(m+.5), y, 8, True)]

# 54: four gold taps by the two hands in turn, each held into a trace
# an eighth later. A star is drawn there out of headless strips: one
# slide to play, and lines for the points of the star.
e.c.longs = [l for l in e.c.longs if not (e.t(54) <= l.tick < e.t(54.5))]
for i in range(4):
    m, left = 54+i/8, i % 2
    side = lambda x, w=0: 16-x-w if left else x
    e.cut(m, side(13, 1))
    e.slide((m, side(11, 5), 5), (m+.125, side(9, 3), 3), ex=True)
    e.draw((m, side(14.7)), (m+3/32, side(8)), (m+5/64, side(14.7)), (m+1/64, side(10.7)), color='YEL')

# 54 and 62: the hand of the gold tap is thrown over the middle in
# 47 ms. One brush where it arrives, the way it moves.
for m, x, cell, way in ((54.75, 5, 7, 'R'), (62.75, 10, 4, 'L')):
    e.cut(m+1/64, x)
    n = e.note(m+1/32, x)
    n.cell, n.width, n.flick = cell, 5, way

# 35, 37 and 39: the hand goes up off one strip and comes down on the
# next at the same edge. The other hand holds the wide one.
for m, x in ((35, 14), (37, 1), (39, 13)):
    e.line(m, x, m+.25, x)
# 51-53: one hand climbs in three ups while the other plays on alone.
for m, xs in ((51.5, (1, 3, 5)), (52.5, (13, 12, 9))):
    e.kind(m, xs[0], 'CHR')
    e.line(m, xs[0], m+.25, xs[1])
    e.line(m+.25, xs[1], m+.5, xs[2])
# 75: the last taps lift and do not come down again.
for x in (1, 13): e.line(75.75, x, 76)

# 11: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(11.25, 11, 11.5, 11)
# 11 and 17: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((11.75, 11, 11), (17.75, 3, 0)):
    e.line(m, x, m+0.25, y)
# 20 and 24: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((20.25, 0, 1), (20.75, 0, 1), (24.25, 0, 4)):
    e.line(m, x, m+0.25, y)
# 24: carry the right flick straight up to the next tap.
e.line(24.75, 7, 25, 7)
# 55 and 63: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m in (55, 63):
    e.line(m, 0, m+0.1875, 0)
    e.line(m, 9, m+0.1875)
# 64 and 65: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((64, 12, 9), (65, 0, 0)):
    e.line(m, x, m+0.1875, y)
save(e, 812, 29)
