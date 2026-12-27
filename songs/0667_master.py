"""㋰責任集合体 MASTER"""
from song import *
from draft import drawing
e = start()
marks = [g for g in e.source.longs if g.kind != 'GUIDE' and not g.head and not g.end]
seconds = e.c.seconds(48) / 48

# 0: one press under the shaking bar, which already has a head.
e.cut(0, 7)

# 8: the two pointed shapes on the wide pair, by their outline.
e.c.crushes = [p for p in e.c.crushes if not e.t(8) <= p.tick < e.t(8.5)]
ear = ((8+54/384, 4), (8+69/384, 1.5), (8+84/384, 2.8), (8+84/384, 4), (8+69/384, 6.5), (8+54/384, 6.5), (8+54/384, 4))
e.draw(*ear, color='BLK')
e.draw(*((m, 16-x) for m, x in ear), color='BLK')

# 9-16: each bar shows a dash or two more, until at 16 they are the
# whole letter. Nothing in it is struck; draw it on the held slide,
# with the dashes that touch as one stroke.
rows = {}
for g in marks:
    if e.t(9.5) < g.tick < e.t(16.125):
        rows.setdefault(g.tick, []).append(g.points[0][1:3])
for t, dashes in rows.items():
    runs = []
    for x, w in sorted(dashes):
        if runs and x-runs[-1][1] < .1:
            runs[-1][1] = x+w
        else:
            runs.append([x, x+w])
    for x, y in runs:
        e.draw((t/384, x+.2), (t/384, min(y, 13)-.2), color='BLK')

# 31-34: the inward flicks at 32 run into the long taper, and
# every head from 33 on is a trace. The right hand stays down from
# 31.75 to the last up: one SLIDE, a step where each stripe begins
# and ends. The left one, free from 32, keeps the lift there.
e.c.crushes = [p for p in e.c.crushes if not e.t(33) <= p.tick < e.t(33.5)]
e.long(32, 12, end=True).air = ''
arm, shake = e.long(32, 8), e.long(33.5, 8)
for i in range(4):
    e.drop(33+i/8, 8)
arm.points += [(e.t(33+i/16), 0, 16, True) for i in range(1, 8)] + shake.points
arm.air = shake.air
e.c.longs.remove(shake)

# 37: right, left, right, left. Each hand has a sixteenth or
# more to itself between its two lifts.
for m, x in ((37.375, 12), (37.5, 14)):
    e.air(m, x, 'AUR')

# 38: the crossing arms begin on traces, 0.03 s outside the
# two taps. The same press slides out to them.
for x, y in ((3, 0), (12, 12)):
    n = e.note(38.75, x)
    e.cut(38.75, x)
    arm = e.long(38+49/64, y)
    arm.points.insert(0, (n.tick, n.cell, n.width, True))
    arm.points[1] = (*arm.points[1][:3], False)
    arm.ex = True

# 40: likewise the right hand draws its half in to the middle.
e.cut(40, 12)
arm = e.long(40+1/64, 7)
arm.points[:1] = [(e.t(40), 8, 8, True), (*arm.points[0][:3], False)]
arm.ex = True

# 41: the right hand flicks out on all five shouts, 0.22 s apart; the
# left one stays on the slide. Their two dots lean the same way.
for i in range(5):
    e.air(41+i/8, 12, 'AUR')
for m, x in ((41+59/128, 8), (41+75/128, 9.4)):
    e.c.crushes = [p for p in e.c.crushes if not (e.t(m) <= p.tick <= e.t(m)+6 and x-3 < p.cell < x+2.5 and p.duration == 1)]
    e.draw((m, x), (m+1/128, x-1.33), color='BLK')
    e.draw((m+1/128, x+1.33), (m+1/64, x), color='BLK')

# 42, 44 and 46: the letter in the circle is not to be hit.
# Take away the head made from one of its strokes and draw it.
for m, x in ((42, 5), (44, 2), (46, 5)):
    e.drop(m+57/384, x)
    e.c.crushes += drawing([g for g in marks if e.t(m+.125) < g.tick < e.t(m+.25)], seconds=seconds)

# 51-52 and the mirrored 55-56: up on the flick, down on the
# same hand's next beat while the other one slides or rests.
for m, x, y in ((51.5, 1, 4), (51.5, 13, 11), (52, 13, 13), (52.5, 1, 1),
                (55.5, 1, 4), (55.5, 13, 11), (56, 1, 1), (56.5, 13, 13)):
    e.line(m, x, m+.25, y)

# 2, 4 and 6: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((2.25, 12, 9), (4.25, 1, 4), (6.25, 9, 9)):
    e.line(m, x, m+0.3125, y)
# 6, 60 and 64: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m, x, y in ((6.75, 4, 0), (60.25, 4, 3), (64.25, 1, 0)):
    e.line(m, x, m+0.1875, y)
# 19 and 23: alternate the flicks over the rests, starting on the
# right.
for m, x in ((19.25, 8), (23.25, 5)):
    e.line(m, x, m+0.25, x)
# 46: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(46.75, 8, 47, 11)
save(e, 667, 29)
