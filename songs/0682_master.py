"""あなたしか見えないの MASTER"""
from song import *
from draft import path
e = start()
e.c.lines.clear()

# 19: one hand crosses the held middle three times, and every
# block on the sides starts on a trace. It stays down: one strip
# out and back, with the middle held still.
e.clear(19.63, 19.91, ('FLK',))
arm = e.long(19.375, 11)
for m, x in ((19+21/32, 11), (19+25/32, 0)):
    side = e.long(m, x)
    e.c.longs.remove(side)
    arm.points += [(side.tick, x, 5, True), (side.last, x, 5, True)]
side = e.long(19+29/32, 11)
e.c.longs.remove(side)
arm.points += side.points
arm.air = side.air
held = e.long(19.375, 5)
held.kind = 'HLD'
held.points = [held.points[0], held.points[-1]]

# 25 and 46: nothing flicks up here. The gold flashes lead one
# finger over the floor, across the hold in the middle.
for m in (25.5, 46.5):
    e.cut(m, 0)
    e.cut(m+.5, 11)
    held = e.long(m, 5)   # the middle flash is the finger passing by
    held.points = [p for p in held.points if p[0] != e.t(m+.25)]
    e.slide(*((m+i/8, x, w) for i, (x, w) in enumerate(((0, 5), (3, 5), (5, 6), (8, 5), (11, 5)))), ex=True)

# 33: the last two flashes are half on the narrow strip, and the
# hand on it passes them.
e.clear(33.6, 33.8, ('FLK',))
arm = e.long(31.875, 0)
t = e.t(33.75)
arm.points = [p for p in arm.points if abs(p[0]-t) > 12] + [(t, 7, 2, True)]
arm.points.sort()

# 36 and 38: the outside hand stays down under a still guide
# that swells on each beat, while the other hand plays.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(36), e.t(38)):
        x = 0 if g.points[0][1] < 8 else 11
        e.clear(g.tick/384, g.last/384+.01, ('CHR', 'FLK'), (0, 3) if x == 0 else (13, 16))
        pulses = {n.tick for n in e.source.notes if n.trace}
        e.c.longs.append(Long('SLD', [(t, x, 5, True) if t in pulses else (t, *q, False)
                                      for t, *q, _ in path(g)], ex=True))

# 43 and 44: while the scroll stands still an eye flashes up
# twice. Nobody judges it. Draw its frame and the eye in it.
for t in (43+31/32, 44+7/32):
    at = lambda *points: [(t+n/384, x) for n, x in points]
    e.draw(*at((2, 2.7), (2, 0), (0, 1.3), (0, 14.7), (2, 16), (2, 13.3), (11, 13.3), (11, 2.7), (2, 2.7)), color='GRY')
    e.draw(*at((6, 10), (8, 6.7), (9, 10), (8, 13.3), (6, 10)), color='YEL')

# 52: three flicks to the left by the free hand, wider each
# time, while the other one is on the strip.
for m in (52.125, 52.25): e.air(m, 0, 'AUL')

# 56: both hands go up together over the rest. 65-66: the wide
# accents change sides, and the hand that made one stays up
# until its next key.
for x in (0, 11): e.line(56.75, x, 57, 0 if x == 0 else 12)
e.air(64.625, 11)
for m, x, m2, y in ((65.25, 8, 65.4375, 8), (65.75, 0, 66, 0), (66.25, 8, 66.5, 8), (66.75, 0, 67.0625, 5)):
    e.line(m, x, m2, y)

# 69-76: the last flashes wander slowly from side to side.
last = sorted((n for n in e.c.notes if n.kind == 'FLK' and n.tick > e.t(69)), key=lambda n: n.tick)
for i, n in enumerate(last):
    to = next((k.cell - n.cell for k in last[i+1:] if k.cell != n.cell), 0) or n.cell - last[-3].cell
    n.flick = 'R' if to > 0 else 'L'

# 1: sustain the central slide release over the rest and land on the
# tap.
e.line(1.75, 4, 2, 8)
# 3: carry the left flick outwards to the next tap.
e.line(3.75, 1, 4, 0)
# 31 and 52: the paired flicks lead to a single wide hit. Keep both
# hands up to that beat.
for m, x, y in ((31.6875, 4, None), (31.6875, 8, 8), (52.6875, 0, None), (52.6875, 8, 8)):
    e.line(m, x, m+0.1875, y)
save(e, 682, 29)
