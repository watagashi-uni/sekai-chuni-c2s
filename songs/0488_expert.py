"""メモリア EXPERT"""
from song import *
from draft import path
e = start()
guides = [g for g in e.source.longs if g.kind == 'GUIDE']
# 5, 10, 13, 16-17, 21, 23, 29, 39-40, 52, 57, 75-76,
# 98, 103, 110-111, 114-115 and 118: the guides start on
# taps or plain traces. Move the strokes back to the floor.
# Preserve both sharp returns and let the final traced flicks
# lift together with the opposite hand.
for line in e.c.lines:
    g = next(g for g in guides if g.tick == line.points[0][0])
    m = g.tick / 384
    ex = m in (39.25, 40.5, 75.75, 76.5)
    air = {111.25: 'AIR', 115.25: 'AIR', 118.5: 'AUR'}.get(m, '')
    pts = path(g)
    # At 115 the draft attached both lines to a single gold
    # note. The right-hand strike belongs on its own guide.
    if m != 115: e.cut(m, pts[0][1])
    e.cut(g.last/384, pts[-1][1])
    # 52, 57, 98 and 103: the second hand attacks to the left
    # of the tip. Separate the three-key lanes by one key.
    if m in (52.25, 57.25, 98.25, 103.25):
        pts[0] = (g.tick, 4, 3, True)
    # 115: leave a key between the left release and right pickup.
    if m == 114.75: pts[-1] = (g.last, 1, 5, True)
    if m in (75.75, 76.5):
        e.glide(3, *((t/384, round(x)) for t, x, _, _ in g.points), ex=True)
    else:
        e.c.longs.append(Long('SLD', pts, ex=ex, air=air))
e.c.lines.clear()

# 7, 35, 44, 62-63, 68-69 and 84: change hands on the
# original strikes. The nearby taps leave little room to rub
# back and forth. Keep the middle traces on the moving strip.
for g in guides:
    m = g.tick / 384
    if not (m in (7.5, 7.75, 68.75, 69, 84, 84.75) or 35 <= m < 35.5
            or 44.125 <= m < 44.75 or 62.75 <= m < 63.5):
        continue
    e.cut(m, round(g.points[0][1]))
    e.clear(m + 1/384, (g.last + 1)/384, ('FLK',))
    width = round(g.points[0][2])
    mid = [n for n in e.source.notes if n.trace and g.tick < n.tick < g.last]
    # 44: leave the first pickup clear of the previous right tip.
    nodes = [(m, 4 if m == 44.125 else round(g.points[0][1]))]
    nodes.extend((n.tick/384, round(n.cell)) for n in mid)
    nodes.append((g.last/384, round(g.points[-1][1])))
    e.glide(width, *nodes, ex=m in (44.125, 68.75, 69))

# 15 and 30: both quick sweeps go to the right, as in the
# original. Leave the much faster outward swipes at 70-71.
for n in e.c.notes:
    if n.kind == 'FLK' and n.tick // 384 in (15, 30): n.flick = 'R'
# 10, 21, 63, 118: protect the first real tap after the tip.
for m in (10.8125, 21.6875, 63.5625, 118.0625): e.kind(m, 5, 'CHR')
# 45: both hands lift and land together across the break.
e.line(45, 1, 45.75, 1)
e.line(45, 12, 45.75, 12)
# 64: the gold sweep finishes on an up trace.
sweep = e.long(64.25, 13, end=True)
sweep.ex, sweep.air = True, 'AIR'

# 82-83: the two strips stop moving, but both fingers stay
# down through the slowdown until the simultaneous up traces.
e.clear(82.875, 83.5)
for x in (1, 12):
    l = e.long(82.75, x, end=True)
    l.points.extend((e.t(m), x, 3, True) for m in (83, 83.25))
    l.air = 'AIR'
# 107: one full-width gold strike feeds both headless branches.
# Keep both moving edges and their two different lifts.
e.cut(107.75, 7)
for l in e.c.longs:
    if l.tick == e.t(107.75): l.ex = True

# 123: the left trace starts on the last step. Follow it
# without picking up again. 124-127: its next guide slows
# down, turns twice and speeds up to the final left sweep.
e.clear(123.25, 127.34375)
e.drop(127.21875, 7)
l = e.long(123.125, 0, end=True)
for start in (123.125, 124.34375):
    ticks = [(n.tick/384, round(n.cell)) for n in e.source.notes
             if n.trace and start <= n.tick/384 <= (123.46875 if start == 123.125 else 127.34375)]
    if start == 123.125:
        e.glide(3, (start, 0), *ticks)
        l.points += e.c.longs.pop().points[1:]
    else:
        e.glide(3, *ticks, ex=True)

# 4-6 and 12-14: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((4.125, 11, 11), (4.375, 0, 4), (6.125, 0, 0), (6.375, 11, 8), (12.125, 0, 0),
                (12.375, 11, 8), (14.125, 11, 11), (14.375, 0, 4)):
    e.line(m, x, m+0.25, y)
# 22, 25 and 30: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x in ((22, 4), (25.375, 11), (30, 0), (30.375, 11)):
    e.line(m, x, m+0.25, x)
# 46 and 47: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x, y in ((46.25, 12, 12), (47, 12, 12), (47.5, 4, 0)):
    e.line(m, x, m+0.25, y)
# 53: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(53.75, 11, 54, 12)
# 54-58: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x, y in ((54.25, 0, 0), (55, 0, 0), (55.5, 8, 11), (57.75, 0, 3), (58.25, 11, 9)):
    e.line(m, x, m+0.25, y)
# 92-101: sustain the flicks over the offbeats on the other side. Land
# on the next hit for that hand.
for m, x, y in ((92.25, 0, 0), (93, 12, 12), (93.5, 12, 11), (97.75, 8, 13), (100.25, 12, 12),
                (101, 0, 0), (101.5, 0, 0)):
    e.line(m, x, m+0.25, y)
save(e, 488, 31)
