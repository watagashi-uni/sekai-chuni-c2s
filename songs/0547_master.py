"""終焉逃避行 MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 3 and 29: cross the floor in one straight stroke with a
# visible step. The other hand still takes the side accents.
e.air(3.375, 0, 'AUL')
for m, x, w, y, b, way in ((3.5, 11, 5, 0, 4, 'AUL'), (29.75, 11, 5, 5, 30, 'AUR')):
    if m == 3.5:
        e.cut(m, x)
    e.cut(b, y)
    mid = (x+y)//2
    e.slide((m, x, w), (m+(b-m)*(x-mid)/(x-y), mid, w), (b, y, w), air=way)
e.air(29.75, 3, 'AUL')

# 10: each small gold strike starts the silent bulge.
for m, x in ((10, 5), (10.25, 8)):
    e.cut(m, x)
    e.long(m, x).ex = True

# 15: one hand sustains the curve. The other sweeps across
# and back twice from one true attack. Do not start again
# at the two left corners. Both hands lift at the end.
e.clear(15, 15.51)
for m in (15.0625, 15.3125):
    e.drop(m, 3)
e.slide((15, 11, 5), (15+1/12, 0, 5), (15.25, 11, 5),
        (15+1/3, 0, 5), (15.5, 11, 5), ex=True, air='AIR')

# 22-23: enter the three returning branches on their free
# side while the long crossing stays down. Split the first
# strike across the two initial arms.
for arm in e.c.longs:
    if arm.tick in (e.t(22), e.t(22.5), e.t(22.75), e.t(23)):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 27: four short rightward swipes beside the held left hand.
# 41: both fast gestures converge on the middle.
for n in e.c.notes:
    if n.kind != 'FLK':
        continue
    if e.t(41.75) < n.tick < e.t(41.85):
        n.flick = 'L' if n.cell > 5 else 'R'

# 50: short guide strokes alternate. Keep their separate
# starts even as the real taps close in beside them.
e.clear(50.125, 50.63, ('FLK',))
for m, x, y in ((50.125, 13, 11), (50.25, 0, 3), (50.375, 11, 8), (50.5, 3, 5)):
    e.cut(m, x)
    z = (x+y)//2
    e.slide((m, x, 3), (m+.125*(z-x)/(y-x), z, 3), (m+.125, y, 3))
e.kind(50.6875, 5, 'CHR')

# 57: keep the two traced gestures before the scroll jump.
# The four centre flashes have one real attack, with all
# later heads judged by contact. Hold to the final release.
e.clear(57, 57.5)
e.slide((57, 11, 3), (57.0625, 8, 3), (57.1875, 13, 3))
e.slide((57.3125, 5, 3), (57.3625, 3, 3), (57.4375, 0, 3))
for i in range(4):
    e.drop(57.5+i/8, 7)
e.slide(*((57.5+i/8, 7, 2) for i in range(5)))

# 6, 16, 18 and 42: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((6, 11), (16, 11), (18, 0), (42.5, 0)):
    e.line(m, x, m+0.25, x)
# 7 and 19: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((7, 11), (19, 0)):
    e.line(m, x, m+0.1875, x)
# 14 and 26: hold both lifts up to the next chord.
for m, x, y in ((14.5, 0, 0), (14.5, 11, 11), (26.5, 0, 0), (26.5, 8, 11)):
    e.line(m, x, m+0.25, y)
# 37: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(37.75, 12, 38, 8)
# 42: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(42, 11, 42.1875, 11)
# 50: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(50, 0, 50.25, 0)
# 52: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(52.25, 0, 52.5, 0)
save(e, 547, 29)
