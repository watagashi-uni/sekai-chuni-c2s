"""比較症候群 MASTER"""
from song import *
from draft import path, trail
e = start()

# 1: the isolated trace stays still. Show its little vertical guide
# without asking for a sideways swipe on two keys.
e.kind(1.75, 7, 'CHR')
for g in e.source.longs:
    if g.tick == e.t(1.75):
        e.c.crushes.extend(trail(g))

# 5-9, 21, 25-27, 81-85: these guides all leave ordinary taps, not
# flicks. Follow the slow traces on the ground and turn at the original
# corners. At 85.5 the left-hand tap starts its own returning stroke.
e.c.lines.clear()
for t, xs, up in (
        (5.125, (9, 11, 9, 8), ''), (5.5, (1, 3, 4), ''),
        (7.125, (12, 11, 9, 8), ''), (9.125, (3, 1, 3, 4), ''),
        (21.375, (7, 9, 12), 'AIR'), (25.375, (7, 9, 12, 9, 7, 9), 'AIR'),
        (27.375, (7, 9, 8, 11), 'AUR'),
        (81.125, (3, 0, 3, 5), ''), (81.5, (12, 9, 7), ''),
        (83.125, (0, 1, 3, 4), ''), (85.125, (9, 12, 9, 7), ''),
        (85.5, (0, 5, 3, 0), '')):
    nodes = [(t + i/8, x) for i, x in enumerate(xs)]
    for m, x in nodes:
        # Some intermediate traces are already absent under the draft line.
        e.clear(m, m + 1/384, keys=(x, x + 4))
    e.glide(5 if t == 27.375 else 4, *nodes, ex=t == 85.5, air=up)

# 20, 22, 24, 52: use the actual critical tap for each headless slide.
for m, key in ((20.25, 10), (22.25, 10), (24.25, 10), (52, 12)):
    e.cut(m, key)
    e.long(m, key).ex = True

# 35: the broad arc pauses at its apex, so a row of flicks would need
# scrubbing in place. Keep both eases and mark the flat centre.
e.clear(35, 35.5)
e.cut(35.5, 0)
g = next(g for g in e.source.longs if g.tick == e.t(35))
arc_points = path(g)
arc_points.append((e.t(35.25), 7, 8, True))
arc_points.sort()
e.c.longs.append(Long('SLD', arc_points, ex=True, air='AUL'))

# 51: both two-note runs travel left; the right hand comes off a tip.
# Keep the six single outward sweeps at 67, 69 and 71 as flicks too.
for n in e.c.notes:
    if e.t(51.125) < n.tick <= e.t(51.25):
        n.flick = 'L'

# 104: both panels contract towards the left. One hand stays on the
# outer edge of the existing slide while the other joins on the tap.
# Keep their common boundary through both intermediate traces.
e.clear(104.375, 104.625)
left = e.long(104.375, 2, end=True)
for i, w in enumerate((7, 5, 4), 1):
    left.points.append((e.t(104.375) + i * 16, 0, w, True))
e.slide((104.375, 8, 8), (104 + 160/384, 7, 6), (104 + 176/384, 5, 6), (104.5, 4, 4), ex=True)
save(e, 712, 30)
