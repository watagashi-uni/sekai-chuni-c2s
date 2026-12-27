"""ファイアダンス MASTER"""
from song import *
e = start()
# 3, 6, 8 and 10: the releases hang over a gap on the
# same side. Land on the next attack or the new arm.
e.c.lines.clear()
e.line(3, 0, 3.25, 0)
for m in (6, 8):
    for x in (0, 11):
        e.line(m, x, 6.25 if m == 6 else 8.375, x)
e.line(8.75, 5, 9, 0)
e.kind(10.625, 5, 'CHR')
e.long(10.875, 12).ex = True
e.line(10.625, 0, 10.875, 5)
e.line(10.625, 5, 10.875, 12)

# 16: hit each straight diagonal once, follow the ground
# beats and lift on the second arrival only.
e.clear(16.25, 16.7)
for m in (16.25, 16.5):
    e.slide(*((m+i/16, 4*i, 4) for i in range(4)), air='AIR' if m == 16.5 else '')

# 20: the first pair of flashes still sits over the two
# converging tips. Fan out through the exposed edges.
e.clear(20.875, 20.895, ('FLK',))
for t, x, y in ((115/128, 1, 1), (115/128, 9, 11),
                (116/128, 0, 0), (116/128, 11, 12)):
    e.place(20+t, x, y, 4)

# 24 and 48: keep each of the original consecutive ups.
e.air(24.5, 0, 'AUL')
for m, xs in ((48.5, (0, 7)), (48.625, (3, 9))):
    for x in xs:
        e.air(m, x)

# 27: follow the fast leftward guide back across the
# field, then stop instead of rubbing the same panel.
# The short independent sweep after the taps goes right.
arm = e.long(26.875, 11)
e.clear(27, 27.38, ('FLK',))
arm.points = [(e.t(26.875), 11, 5, True), (e.t(26.9375), 5, 5, True),
              (e.t(27), 0, 5, True), (e.t(27.125), 5, 5, True),
              (e.t(27.25), 11, 5, True), (e.t(27.375), 11, 5, True)]
e.drop(27.875, 0)
e.add('TAP', 27.875, 0, 5)
for i, x in enumerate((3, 5, 8, 11), 1):
    e.add('FLK', 27.875+i/32, x, 5, flick='R')

# 28: the left tremor starts under the full-width pulse.
# Keep the shaking on both sides and the held centre.
e.long(28.75, 0).ex = True
e.line(29, 0, 29.25, 5)
e.line(29, 5, 29.25, 12)

# 30-32: after the real chord, keep contact throughout
# the speed jump. The alternating headless blocks and
# full-width ticks need no fresh hits. Keep the drawn
# counterpoint, the pulse rhythm and the real last up.
arm = e.long(30.375, 0)
arm.kind, arm.air = 'SLD', 'AIR'
arm.points[-1] = (arm.last, 0, 8, False)
for m, x in ((30.625, 8), (30.8125, 0), (31, 8), (31.1875, 0)):
    e.drop(m, x)
    arm.points.append((e.t(m), 0, 16, True))
e.clear(31.375, 32.01, ('FLK',))
arm.points.extend((e.t(31.375+i/16), 0, 16, True) for i in range(11))

# 32: the centre flash lies on the old hold. Carry that
# hand left through the widening trace while the free
# finger lands on the right, then lift both ways.
e.cut(32.75, 5)
arm = e.long(32.5, 5)
arm.kind, arm.air, arm.ex = 'SLD', 'AUL', True
arm.points[-1] = (e.t(32.75), 5, 6, True)
arm.points.extend([(e.t(32.765625), 3, 5, False), (e.t(32.78125), 0, 5, True),
                   (e.t(33), 0, 5, True)])
e.drop(32.78125, 0)
e.long(32.78125, 11).ex = True

# 35, 39 and 47: turn sharply at the middle trace, then
# lift in the direction of the returning sweep.
for m, x, way in ((34.875, 11, 'AUR'), (38.875, 0, 'AUL'), (46.875, 0, 'AUL')):
    arm = e.long(m, x)
    arm.points = [(e.t(m), x, 5, True), (e.t(m+.0625), 5, 5, True), (e.t(m+.125), x, 5, True)]
    arm.air = way

# 49: the first pair moves to the left just like the third.
e.note(49, 5).flick = 'L'

# 16: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(16.6875, 12, 17.0625, 8)
# 33-38: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((33.25, 0, 3), (33.75, 0, 3), (34, 11, 8), (34.25, 0, 3), (37.25, 11, 8),
                (37.75, 11, 8), (38, 0, 3), (38.25, 11, 8)):
    e.line(m, x, m+0.25, y)
# 33-38 and 45-46: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((33.5, 11, 8), (34.5, 11, 8), (37.5, 0, 3), (38.5, 0, 3), (45.5, 0, 4), (46.5, 0, 4)):
    e.line(m, x, m+0.1875, y)

# 28: finish the rightward stroke on the side up.
# The other hand can take the centre lift that follows.
e.air(28, 11)
save(e, 576, 29)
