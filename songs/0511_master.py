"""如月アテンション MASTER"""
from song import *
from draft import path
e = start()
e.c.lines.clear()
# 3: follow the short return on the floor to the side lift.
e.cut(3.75, 11)
e.cut(4, 11)
e.slide((3.75, 11, 5), (3.875, 5, 4), (4, 11, 5), air='AUR')

# 11: hold the original tip through the long shallow sweep.
# The other hand lifts again before the chords resume.
e.clear(11.5, 12.01, ('FLK',))
arm = e.long(10.875, 0)
arm.points.extend([(e.t(11.5+2/11), 7, 4, True),
                   (e.t(12-2/11), 4, 4, True), (e.t(12), 0, 4, True)])
e.line(10.875, 7, 12, 8)
e.long(34.25, 5).ex = True
e.line(33.875, 0, 34.25, 5)

# 45: the wide entrance contracts to a four-panel guide.
# Its one-panel oscillation can be held in place.
e.cut(45.875, 0)
e.cut(46.5, 1)
e.slide((45.875, 0, 16), (45.875+2/384, 0, 4, False),
        *((46+i/8, 1-i%2, 4) for i in range(5)))

# 49-50: all three left trace flicks lie on real hold ends.
# Lift there, keeping both the widening holds and their gaps.
for m in (49.25, 49.75, 50.25):
    e.cut(m, 0)
    e.long(m, 0, end=True).air = 'AUL'

# 56: the two curving guides meet, then separate for the side
# lifts. Leave the intervening left tap in its original place
# as the head of the second arm.
e.clear(56.25, 56.76, keys=(10, 16))
e.clear(56.5, 56.76, keys=(0, 5))
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(56.25), e.t(56.5)):
        right = g.tick == e.t(56.25)
        nodes = []
        for t, x, w, _ in path(g):
            if t == e.t(56.625):
                nodes.append((t, 6 if right else 5, 5, True))
            elif t % 48 == 0:
                nodes.append((t, round(x), round(w), True))
            else:
                nodes.append((t, x, w, False))
        e.c.longs.append(Long('SLD', nodes, air='AUR' if right else 'AUL'))

# 60-61: use the right edge for the second entry when the
# first arm is full width. Give both sides a head on the fan.
for arm in e.c.longs:
    if arm.tick == e.t(60.125):
        x, w = 11, 5
    elif arm.tick == e.t(61.375):
        x, w = (0 if arm.points[-1][1] == 0 else 8), 8
    else:
        continue
    arm.points[:1] = [(arm.tick, x, w, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True

# 63: both short diagonals travel left in parallel.
e.clear(63.5, 63.64)
for x in (5, 12):
    e.slide((63.5, x, 4), (63.55, x-2, 4), (63.625, x-5, 4))

# 69: the right side only widens before the paired up.
e.cut(69, 8)
e.clear(69, 69.25, ('FLK',))
e.slide((69, 8, 4), (69.1875, 8, 4), (69.25, 8, 8), air='AUR')

# 75: protect the left-hand taps from the expanding panel.
# The final centre coincides with the held finger even on
# an ExTAP. Keep the increasing widths on the open side.
for m, w in ((75.625, 11), (75.75, 13)):
    e.place(m, 0, 0, w)
    e.kind(m, 0, 'CHR')
# 77-78: keep both successive side lifts.
e.air(77.625, 11, 'AUR')
e.air(78.625, 0, 'AUL')

# 80: the fast gestures lead directly onto the already held
# right half. Swipe towards it from the two left strikes.
for m in (80.25, 80.5):
    e.note(m+1/48, 3).flick = 'R'
save(e, 511, 29)
