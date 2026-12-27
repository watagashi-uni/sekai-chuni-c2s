"""ハイドレンジア MASTER"""
from song import *
from draft import path

e = start()
# m4.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# 45: the new arm forks from the critical trace under the other hand.
e.long(45, 5).ex = True

# 47-48: hold the centre through the three shrinking pulses. Follow
# both edges of each guide, with the traces as steps. The other hand
# rejoins on the last pulse for the two outward flicks.
arm = e.long(46, 4)
for guide in e.source.longs:
    if guide.kind == 'GUIDE' and e.t(47) <= guide.tick < e.t(47.75):
        arm.points.extend(path(guide)[1:])
e.c.crushes = [z for z in e.c.crushes if z.interval or not e.t(47) <= z.tick < e.t(47.75)]
for m in (47.25, 47.5): e.cut(m, 8)
for tip in [l for l in e.c.longs if l.tick == e.t(47.75)]:
    if tip.air == 'AUL':
        arm.points.extend(tip.points[1:])
        arm.air = tip.air
        e.c.longs.remove(tip)
    else:
        tip.ex = True

# 48.5: the two outside hits lead back through the intermediate
# traces in 37 ms. Take them all the way into the two unheaded
# strips, keeping the outward releases and the shared centre.
for tip in e.c.longs:
    if tip.tick != e.t(48.5) + 4: continue
    x, y = (0, 3) if tip.air == 'AUL' else (12, 9)
    e.cut(48.5, x)
    t = e.t(48.5)
    tip.points[:1] = [(t, x, 4, True), (t+4, y, 4, True), (t+8, 5, 6, True)]
    tip.ex = True

# m60: strike the full tap once and lift on its overlaid trace.
for m, x in ((60.75, 5), (60.875, 0)):
    e.cut(m, x+1)
    e.place(m, x, x, 11)
    e.air(m, x)

# m65-66: only the three keys outside the release need a swipe.
e.place(65.75, 0, 0, 3)
e.place(66, 15, 13, 3)

# m6.75: the guide ends on a flick. Lift from the strip.
e.long(6.75, 0, end=True).air = 'AIR'

# m30.5: carry the lifts across the gap to the next keys.
e.kind(30.5, 3, 'CHR')
e.line(30.5, 3, 30.75, 0)
e.line(30.5, 8, 30.75, 11)
e.line(32.5, 4, 32.75, 0)
e.line(32.5, 12, 32.75, 8)
e.line(52.5, 0, 52.75, 0)
e.line(52.5, 8, 52.75, 8)
e.kind(54.5, 0, 'CHR')
e.line(54.5, 0, 54.75, 3)
e.kind(54.5, 11, 'CHR')
e.line(54.5, 11, 54.75, 8)

# m26: alternate across the full width from the wide tail,
# lifting off the final stroke on the up trace.
for m, direction in ((26.5625, 'L'), (26.625, 'R'), (26.6875, 'L'), (26.75, 'R')):
    e.note(m, 0).flick = direction
e.air(26.75, 0)

# 1: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(1, 11, 1.25, 8)
# 8, 12 and 19: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x, y in ((8, 9, 8), (12, 1, 5), (19.5, 0, 3)):
    e.line(m, x, m+0.25, y)
# 14-15 and 35-37: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((14, 11, 12), (14.5, 0, 0), (15, 3, 0), (35, 8, 8), (37, 0, 0)):
    e.line(m, x, m+0.25, y)
# 15, 16 and 19: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((15.5, 3, 0), (16.5, 8, 11), (19, 7, 9)):
    e.line(m, x, m+0.25, y)
# 23 and 24: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((23.5, 0, 4), (24.5, 11, 9)):
    e.line(m, x, m+0.1875, y)

# 3.9375: the three leftward traces end on the wall. Protect the
# repeat there and leave the middle tap alone.
e.kind(3.9375, 0, 'CHR')

# 20.5: trade the moving strip at the up trace. The
# right leaves the taps to take the strip. Left returns
# from the centre to the next tap on its side.
e.kind(20.5, 4, 'CHR')
e.line(20.5, 4, 20.75, 3)
save(e, 763, 28)
