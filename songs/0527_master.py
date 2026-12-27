"""Unpoison MASTER"""
from song import *
e = start()
from draft import path, span
e.ground()
e.flow()


def follow(arm, g, shown, air='', half=None):
    """The hand of `arm` goes on along the guide g, with a visible step at the
    ticks of `shown` (their traces' keys) and at its end. half: only the keys
    of that side, where two guides cover the whole field together."""
    traces = {n.tick: span(n.cell, n.width) for n in e.source.notes if n.trace and n.tick in shown}
    points = []
    for t, x, w, _ in path(g)[1:]:
        if half == 'L': w = min(x+w, 8)-x
        if half == 'R': x, w = max(x, 8), x+w-max(x, 8)
        points.append((t, x, w, False))
    points = [p for p in points if p[0] not in traces and arm.last < p[0] < g.last] + [(t, *traces[t], True) for t in traces]
    end = (g.last, round(x), round(w), True)
    arm.points += sorted(p for p in points if p[0] < g.last) + [end]
    arm.air = air


def guide(m, x):
    return min((g for g in e.source.longs if g.kind == 'GUIDE' and abs(g.tick-e.t(m)) <= 1), key=lambda g: abs(g.points[1][1]-x))


# 16: the traces go on where the strip with five steps ended.
e.drop(16+31/48, 7)
arm = e.long(16.375, 7)
arm.points += [(e.t(16+2/3), 7, 2, True), (e.t(16+17/24), 7, 2, True)]

# 24 and 50: two arms meet in the middle and open again along the
# guides, to a flick up at both sides. The traces on the way in
# span both arms; the draft had their steps on the left one only.
e.c.crushes = [p for p in e.c.crushes if not (e.t(24.7) < p.tick < e.t(25) or e.t(50.7) < p.tick < e.t(51))]
e.clear(25, 25.01, ('FLK',))
e.clear(51, 51.01, ('FLK',))
for m in (24.5, 50.5):
    left, right = e.long(m, 0), e.long(m, 12)
    right.points[1:1] = [(e.t(m+1/8), 8, 5, True), (e.t(m+3/16), 7, 5, True)]
    follow(left, guide(m+.25, 0), (), 'AIR', 'L')
    follow(right, guide(m+.25, 12), (), 'AIR', 'R')

# 29: the hand that came over with the gold strip goes back over
# nine traces 0.06-0.08 s apart, straight into the next strip.
e.clear(29.01, 29.35, ('FLK',))
arm, last = e.long(28.75, 0), e.long(29.375, 0)
follow(arm, guide(29, 5), [e.t(m) for m in (29.0625, 29.125, 29+5/24, 29+7/24)])
e.c.longs.remove(last)
arm.points += last.points[1:]
arm.air = last.air

# 32: the strip runs on in teeth to the left edge, twelve traces
# 0.04 s apart. One jagged way for the same hand to the last.
e.clear(32.96, 33.01, ('FLK',), (0, 8))
e.drop(32+37/48, 5)
follow(e.long(32.375, 0), guide(32.75, 5), [e.t(m) for m in (32.8125, 32.875, 32.9375)])

# 36: the last trace is on the same keys, still held.
e.cut(36.875, 1)
e.long(36.75, 1).points[-1] = (e.t(36.875), 1, 3, True)

# 38-41: beside a strip that ends, both hands swipe the way their
# traces lie: left, right, left. Off the tail only its free side.
for m, x, way in ((39.5, 9, 'L'), (40.5, 3, 'R'), (41.5, 9, 'L')):
    n = e.note(m+1/64, x)
    n.kind, n.flick = 'FLK', way
for m, x, y in ((39.5, 1, 1), (40.5, 13, 12), (41.5, 1, 1)): e.place(m+1/64, x, y, 3)
for m, x in ((38.75, 0), (38.75+1/64, 1)): e.note(m, x).flick = 'R'

# 42 and the end: a guide that closes in behind the full-width key
# and one that runs off the last trace. Nothing is played on them.
for g, sides in ((guide(42, 0), (0, 1)), (guide(58.5, 0), (1,))):
    line = [p for p in path(g) if p[0] >= e.t(58.75)] if len(sides) == 1 else path(g)
    for s in sides: e.draw(*((t/384, x+s*w) for t, x, w, _ in line))

# 57: the strip is flung off to the right.
e.long(57, 10, end=True).air = 'AUR'

# 58: seven traces 0.08 s apart beside the other hand's strip.
e.clear(58.5, 58.76, ('FLK',))
e.slide((58.5, 12, 4), (58+7/12, 9, 4), (58+2/3, 7, 4), (58.75, 4, 4), ex=True)

# Lifts with the other hand on a strip or at rest until the next
# key: 17-18, 43-44, the wide gold ones, and the pair at 31.
for m, x, y in ((17.5, 0, 0), (18.5, 11, 12), (43.5, 5, 5), (44.5, 7, 7),
                (22.75, 0, 0), (31, 0, 5), (31, 8, 12), (48.75, 8, 12), (56.75, 0, 0)):
    e.line(m, x, m+.25, y)

# 17, 43 and 44: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((17, 11, 12), (43, 0, 0), (44, 9, 12)):
    e.line(m, x, m+0.125, y)
# 21: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(21.5, 11, 21.75, 11)
# 25 and 52: hold both lifts through the rest. Only the side with a new
# hit needs to land.
for m, x, y in ((25, 0, 5), (25, 11, None), (52, 0, None), (52, 12, 8)):
    e.line(m, x, m+0.125, y)
# 48: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(48, 0, 48.1875, 0)
save(e, 527, 28)
