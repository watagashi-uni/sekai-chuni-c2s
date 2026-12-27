"""神っぽいな MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 15, 19, 45 and 73: guide the arms only from genuine ups.
for m, x, y in ((15.375, 12, 4), (73.375, 0, 5)):
    e.kind(m, x, 'CHR')
    e.long(m+.25, y).ex = True
    e.line(m, x, m+.25, y)
e.line(15.375, 0, 15.625, 0)
e.line(73.375, 11, 73.625)
e.long(20, 5).ex = True
e.line(19.75, 7, 20, 5)
e.line(45.75, 0, 46)

# 22-23: wide, mirrored trace returns. Give each arc the
# same width all the way to the outward lift. Keep a visible
# relay at the inner extreme and the separate opposite strike.
for m, w, xs, way in ((22.5, 5, (11, 5, 4, 5, 11), 'AUR'),
                       (22.75, 5, (0, 5, 7, 5, 0), 'AUL'),
                       (23, 7, (9, 3, 1, 3, 9), 'AUR'),
                       (23.25, 7, (0, 7, 8, 7, 0), 'AUL')):
    e.drop(m, xs[0])
    e.glide(w, *((m+i/16, x) for i, x in enumerate(xs)), ex=m >= 23, air=way)

# 27: both left swipes travel away from the real right ups.
# 37 and 61: take the two longer diagonals in one stroke
# along the floor, keeping the original strike and trace beats.
for m, xs in ((37.75, (8, 5, 3, 0)), (61.75, (5, 8, 11, 13))):
    e.cut(m, xs[0])
    e.cut(m+.1875, xs[3])
    e.glide(3, *((m+i/16, x) for i, x in enumerate(xs)))
# 49: the two arms leave their tips together to the right.
e.note(49+23/32, 3).flick = 'R'

# 53: both hands can stay down through the alternating centre
# and outer flashes. Continue the real arms, keep the pulses
# at their exact ticks and lift outward at 54.
e.clear(53.75, 54.01, ('FLK', 'CHR'))
e.drop(53+25/32, 9)
for x, way in ((0, 'AUL'), (8, 'AUR')):
    arm = e.long(53, x)
    for i in range(1, 16):
        a, w = ((3 if not x else 8), 5) if i%2 else ((0 if not x else 9), 7)
        arm.points.append((e.t(53.75+i/64), a, w, i == 8))
    arm.points.append((e.t(54), x, 8, True))
    arm.air = way

# 63-68: both hands begin on their taps, stay in place for
# one sample and move together. The wider outside arm lifts;
# the other one stops a 32nd earlier without a new strike.
for m, x, y, d in ((63.875, 5, 12, -1), (64.875, 5, 12, -1),
                    (67.875, 7, 0, 1)):
    e.drop(m, x)
    e.cut(m, y)
    e.clear(m, m+.125, ('FLK',))
    e.slide((m, x, 4), (m+1/32, x, 4, False), (m+1/16, x+d, 4),
            (m+3/32, x+2*d, 4, False), (m+.125, 0 if d < 0 else 7, 9),
            air='AUL' if d < 0 else 'AUR')
    e.glide(4, (m, y), (m+1/32, y), (m+1/16, y+d), (m+3/32, y+4*d))

# 72 and 76: keep the actual tap on the open half of the
# other hand's short hold and guard it against a broad touch.
e.kind(72.75, 0, 'CHR')
e.kind(76.75, 12, 'CHR')

# 21: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(21.75, 8, 22, 12)
# 22: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(22, 0, 22.25, 0)
# 22: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(22.25, 12, 22.5, 11)
# 39, 63 and 66: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((39, 0), (63, 8), (66, 0)):
    e.line(m, x, m+0.25, x)
# 42: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(42, 8, 42.1875, 8)
save(e, 385, 29)
