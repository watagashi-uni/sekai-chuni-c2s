"""幽玄ノ乱 MASTER"""
from song import *
from draft import path, span
e = start()
source = load_pjsk(sys.argv[1])

# 32-38: the three up flicks are 100 ms apart. Lift on the last
# two with opposite hands, even when they span the field. At 39
# left, right, left gives the left hand 300 ms between lifts.
for m in (38.625, 39.375, 39.5):
    e.air(m, 8)

# 41-43: the three overlapping traces at 50 ms intervals lead into
# matching slides. Follow both guides in one touch each. The next
# two critical taps are gold heads. Lift left on the final trace.
for m in (41.25, 41.75):
    assert e.clear(m, m + .25) == 4
    points = [(n.tick/384, *span(n.cell, n.width), False) for n in source.notes
              if e.t(m) <= n.tick < e.t(m + .25)]
    e.slide(points[0][:3], *points[1:-1], points[-1][:3])
e.cut(42, 8)
for m in (42, 42.5):
    e.long(m, 8).ex = True
e.long(43, 1, end=True).air = 'AUL'

# 43 and 47: the two zero-duration holds start the headless curves.
# Keep the separate strike over the moving ribbon at 44.
e.cut(43, 8)
e.cut(47, 1)

# 77: last left and right strokes of the outward run. The left
# hand takes the full-width accent at 78, 300 ms after 77.625.
e.air(77.75, 12, 'AUR')

# m96-97: the five pulses grow from left to right. Continue
# on the previous strip with a relay each quarter and hit the
# two new gold accents on the outside three keys. Keep every
# original 12-tick shake, opening out just after the strike.
e.c.longs = [l for l in e.c.longs if not e.t(96) <= l.tick <= e.t(97)]
for g in source.longs:
    if e.t(96) <= g.tick <= e.t(97):
        if g.tick == e.t(96):
            e.cut(96, 2)
        elif not g.head:
            n = e.note(g.tick/384, 2)
            n.cell, n.width = (8 if g.tick == e.t(96.5) else 13), 3
        e.c.longs.append(Long('SLD', path(g), ex=not g.head, air='AIR' if g.flick else ''))

# 97.5, 103.5, 105.5, 107.5: the centred pairs are separate hands,
# one lift each, with 200 ms to the other hand's hit.
for m in (103.5, 105.5, 107.5):
    e.air(m, 8)

# 120.5: cross the other hand along one rightward guide. A trace
# over its release at 120.75 belongs to this same continuous motion.
e.cut(120.5, 2)
assert e.clear(120.5, 120.75, ('FLK',)) == 3
e.drop(120.8125, 9)
guide, = [g for g in source.longs if g.tick == e.t(120.5)]
e.c.longs.append(Long('SLD', path(guide)))

# 121: nine up traces on the same left edge, growing to full width.
# Lift on the first, follow the next seven pulses with separate plates
# at their own widths and use the line's final action for the last.
# Finish on the exposed left half before the right tap 200 ms later.
e.drop(121, 2)
e.add('CHR', 121, 0, 5)
e.line(121, 2, 121.5)
e.c.lines[-1].points[-1] = (e.t(121.5), 0, 8, 5.0, True)
pulses = [n for n in source.notes if e.t(121) < n.tick < e.t(121.5)]
assert len(pulses) == 7 and all(n.trace and n.flick == 'U' for n in pulses)
for n in pulses:
    e.plates((n.tick/384, *span(n.cell, n.width), 5))

# 31 and 135-139: hold both flicks up to the next chord.
for m, x, y in ((31.25, 0, 0), (31.25, 9, 8), (135.75, 0, 1), (135.75, 9, 9), (137.75, 0, 0),
                (137.75, 9, 9), (139.75, 0, 1), (139.75, 9, 9)):
    e.line(m, x, m+0.375, y)
# 96: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(96, 8, 96.5, 8)
# 106, 108 and 133: the paired flicks lead to a single wide hit. Keep
# both hands up to that beat.
e.land_pair(106.125, 1, 9, 106.5, 4)
e.land_pair(108.125, 0, 9, 108.5, 3)
e.land_pair(133.75, 1, 9, 134.125, 4)
save(e, 708, 35)
