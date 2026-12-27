"""マーシャル・マキシマイザー MASTER"""
from song import *
e = start()
e.c.lines.clear()
# 1: both chains lead straight into trace-headed slides. Follow
# each column out to the edge; do not flick and re-press there.
e.clear(1, 1.125, ('FLK',))
for x, a, b in ((0, 3, 1), (13, 11, 12)):
    arm = e.long(1.125, x)
    arm.points[:0] = [(e.t(1), a, 2, True), (e.t(1.0625), b, 3, True)]
    arm.ex = True

# 5, 9 and 21: both arms sweep the same way off the chord.
# Keep two quick flicks each, facing the direction of travel.
for m, way in ((5.875, 'R'), (9.875, 'L'), (21.875, 'R')):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m+.125) and n.kind == 'FLK':
            n.flick = way

# 13, 17 and 20: rise over the gap and return together.
for m, a, b, x in ((13.625, 5, 12, 0), (17.625, 0, 7, 12)):
    e.long(m+.375, x).ex = True
    for old, new in ((a, 0), (b, 12)):
        e.kind(m, old, 'CHR')
        e.line(m, old, m+.375, new)
e.kind(20.625, 0, 'CHR')
for m, x, y in ((20, 0, 11), (20.625, 0, 7)):
    e.line(m, x, m+.25, 0)
    e.line(m, y, m+.25, 12)

# 36-38: all 45 alternating traces share the same left keys.
# One steady hand covers the pulse, the other plays the taps.
# Retain every lateral change and the up at the last trace.
e.clear(36, 38.8, ('FLK', 'CHR'), keys=(0, 4))
e.slide(*((36+i/16, i%2, 3, i%4 == 0) for i in range(45)),
        ex=True, air='AIR')

# 65-66: the slow four-step diagonals stay on the ground
# through the last trace beside the other hand's tap or hold.
for m, x in ((65.625, 0), (66.625, 5)):
    e.clear(m, m+.26, ('TAP', 'CHR', 'FLK'), keys=(0, 10))
    xs = (0, 1, 3, 4, 5) if not x else (5, 4, 3, 1, 0)
    e.glide(4, *((m+i/16, a) for i, a in enumerate(xs)))

# 26: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(26.625, 4, 26.875, 4)
# 27 and 45: alternate the flicks over the rests, starting on the
# right.
for m, x, y in ((27.75, 8, 11), (45.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 28 and 53: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((28, 0, 4), (53.5, 12, 8)):
    e.line(m, x, m+0.375, y)
# 30, 42 and 50: hold both flicks up to the next chord.
for m, x, y in ((30, 0, 5), (30, 12, 12), (42, 0, 0), (42, 12, 12), (50, 0, 0), (50, 12, 12)):
    e.line(m, x, m+0.25, y)
# 38: keep the left hand up from the slide release to the next tap
# while the right takes the two taps.
e.line(38.75, 0, 39.125, 3)
# 55-63 and 68-69: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((55.5, 0, 4), (58.25, 0, 0), (59.25, 0, 0), (62.25, 12, 12), (63.25, 12, 12),
                (68.625, 0, 0), (69.125, 12, 12)):
    e.line(m, x, m+0.25, y)
# 63: keep the left hand up from the flick to the next hold while the
# right follows the long note.
e.line(63.75, 4, 64, 0)
save(e, 410, 29)
