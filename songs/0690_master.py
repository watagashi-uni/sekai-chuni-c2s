"""惑星ループ MASTER"""
from song import *
from draft import path
e = start()
PJSK = e.source
e.c.crushes = []
guide = lambda a, b: next(g for g in PJSK.longs if g.kind == 'GUIDE' and g.tick == e.t(a) and g.last == e.t(b))

# 0-2: the scroll stands still over planets and stars that come
# down step by step. None is ever played: draw them where the
# scroll shows a tick, a cross for a planet, a stroke for a star.
fast = [t for t, d, v in e.c.sfl if v > 1000]
for g in PJSK.longs:
    if g.tick > e.t(2.01) or g.tick in fast: continue
    t = g.tick/384
    if any(p[2] >= 4 for p in g.points):
        x = min(p[1] for p in g.points)
        e.draw((t, x+.3), (t+1/384, x+3.7), color='YEL')
        e.draw((t, x+3.7), (t+1/384, x+.3), color='YEL')
    else:
        a, b = g.points[0], g.points[-1]
        e.draw((t, a[1]+a[2]/2), (t+1/384, b[1]+b[2]/2))

# 32, 40 and 82: the tap runs through one trace straight into the
# strip that waits at the edge, all in 45 ms: one hand, one SLIDE.
# At 82.875 the hold in the middle goes to the other edge likewise.
for m, x, y in ((32.5, 4, 0), (40.5, 8, 12), (82, 5, 0)):
    n = e.note(m, x)
    e.cut(m, x)
    e.clear(m+1/384, m+1/32, keys=(0, 9) if y == 0 else (7, 16))
    arm = e.long(m+1/32, y)
    arm.points.insert(0, (n.tick, n.cell, n.width, True))
    arm.ex = arm.ex or n.kind == 'CHR'
e.drop(82.75, 5)
e.cut(82.875+1/64, 8)
arm = e.long(82.875+1/32, 11)
arm.points[:0] = [(e.t(82.75), 5, 6, True), (e.t(82.875), 5, 6, True)]

# Elsewhere a tap or a tip throws the hand aside along a guide of
# 20-90 ms, critical traces too. Flick the way the guide goes; out
# of a tip sweep only the keys beside it.
for g in PJSK.longs:
    if g.kind != 'GUIDE' or g.last-g.tick > 24: continue
    (t, x, *_), (u, y, *_) = g.points[0], g.points[-1]
    if abs(y-x) < 1: continue
    tail = next((l.points[-1][1:3] for l in e.c.longs
                 if l.last == t and abs(l.points[-1][1]-x) <= 1), None)
    for n in e.c.notes:
        if not t < n.tick <= u: continue
        a, w = g.at(n.tick)
        if min(n.cell+n.width, a+w)-max(n.cell, a) < 1.5: continue
        n.kind, n.flick = 'FLK', 'R' if y > x else 'L'
        if tail:
            left, right = n.cell, n.cell+n.width
            if y > x: left = max(left, sum(tail))
            else: right = min(right, tail[0])
            n.cell, n.width = left, right-left

# 3-9: one hand swings on the edge, the other goes up on the
# third beat and comes down on the gold tap of the fourth.
for m, x, y in ((3.5, 4, 5), (4.5, 5, 5), (5.5, 7, 5), (7.5, 5, 7), (8.5, 4, 7), (9.5, 4, 8)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
# 18: both hands swing outwards and come back to the next pair.
e.line(18.75, 0, 19, 0)
e.line(18.75, 9, 19, 9)

def heart(m, x, color):
    """A tip below, two lobes above, as wide as PJSK's."""
    half = [(0, 0), (1/32, 2.7), (1/16, 3.9), (3/32, 3.7), (1/8, 2.4), (1/8, 1.6), (3/32, .4), (5/64, 0)]
    for s in (-1, 1): e.draw(*((m+a, x+s*b) for a, b in half), color=color)


# The letter "a": a bar, a stem, and the stroke that falls to the
# left, turns up and closes over the stem to the right.
A = [[(-.72, .78), (.72, .78)], [(0, 1), (-.04, .55), (.02, .1)],
     [(.42, .5), (.1, .15), (-.35, 0), (-.75, .03), (-.93, .2), (-.8, .38), (-.4, .52),
      (.1, .55), (.6, .46), (.9, .3), (.85, .12), (.45, 0)]]


# 26, 76 and 80: a heart inside the ring, and on the two strips.
heart(26.3125, 8, 'RED')
for m in (76.5625, 80.5625): heart(m, 32/3, 'BLK')
# 31, 39 and 47: a sung "a" written on the broad hold.
for m, x, wide in ((31, 8, 6), (39, 8, 6), (47, 34/3, 3.1)):
    write(e, m+1/64, 7/64, A, x, wide)
# 56: the full-width tap stands in the guide for a quarter: a hold,
# like the ones before, with the letter growing on it. The draft
# took the cross of the large one for a third hand.
e.drop(56+9/64, 5)
e.cut(56, 0)
e.hold(56, 56.25, 0, 16)
e.draw((56+1/64, 15.2), (56+1/32, 14), color='BLK')
write(e, 56+3/64, 7/128, A, 34/3, 3.1)
write(e, 56+1/8, 7/64, A, 20/3, 6)

# 47-55: one guide winds up the field with a critical trace on every
# half, tying a loop at each. The left hand comes from its hold and
# stays down to 51, the right takes over there to 55, with a step
# for every trace. The loops are drawn beside the strip.
def wind(m, xs, points):
    """From xs[0] at m to the next place each half, as the guides bend."""
    for k, (x, y) in enumerate(zip(xs, xs[1:])):
        a = m+k/2
        first = a if a == 51 else a+1/8   # until then the guide crosses its loop
        run = [p for p in path(guide(a, a+.5)) if p[0] >= e.t(first)]
        if first > a: points.append((e.t(first), x, 3, False))
        for t, c, *_ in run[1:-1] if x != y else ():
            points.append((t, round(x+(y-x)*(c-run[0][1])/(run[-1][1]-run[0][1]), 3), 3, False))
        points.append((e.t(a+.5), y, 3, True))
    return points


e.drop(46.9375, 0)
for m in [47.5+i/2 for i in range(15)]:
    if m != 51: e.clear(m, m+1/384, ('TAP', 'CHR'))
e.clear(51, 51+1/384)
for l in [l for l in e.c.longs if l.tick == e.t(51)]: e.c.longs.remove(l)
narrow = [(t, 0, w, False) for t, _, w, _ in path(guide(47, 47.5))[1:-1]]
left = [(e.t(46.9375), 0, 5, True), (e.t(47), 0, 5, True)]+narrow+[(e.t(47.5), 0, 3, True)]
e.c.longs.append(Long('SLD', wind(47.5, (0, 3, 5, 7, 7, 5, 3, 0), left)))
e.c.longs.append(Long('SLD', wind(51, (6, 13, 10, 8, 6, 6, 8, 10, 13), [(e.t(51), 6, 3, True)]), ex=True))
for m in [47.5+i/2 for i in range(15)]:
    if m == 51: continue
    for g in PJSK.longs:
        if g.kind == 'GUIDE' and g.tick == e.t(m):
            e.draw(*((t/384, x+w/2) for t, x, w, _ in path(g) if t <= e.t(m+1/8)))

# 71-73: nothing but two bars at the edges while the scroll flies.
for x in (.3, 3.7, 12.3, 15.7): e.draw((71.875+1/64, x), (73, x))

# 27: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(27.625, 0, 28, 3)
# 30: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(30.25, 12, 30.5, 12)
# 36, 44, 61, 69 and 82: sustain the flicks over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((36.875, 0), (44.875, 0), (61.875, 0), (69.875, 11), (82, 11)):
    e.line(m, x, m+0.25, x)
# 37, 45, 61 and 76: alternate the flicks, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((37.875, 0, 0), (45.875, 11, 12), (61, 0, 3), (76.875, 8, 11)):
    e.line(m, x, m+0.25, y)
# 62: keep the right hand up from the flick to the next slide while the
# left takes the intervening tap.
e.line(62.25, 11, 62.5, 11)
save(e, 690, 29)
