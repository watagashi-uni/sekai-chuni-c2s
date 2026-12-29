"""パンダヒーロー MASTER"""
from song import *
from draft import span, trail
e = start()
# 28 and 30: on each side the last trace is still in the
# same place as the tip. Hold to it beside the opposite tap.
for m, x in ((28.1875, 7), (28.6875, 5), (30.1875, 7), (30.6875, 7)):
    l = e.long(m, x, end=True)
    e.cut(m + 1/16, x)
    l.points.append((e.t(m + 1/16), *l.points[-1][1:3], True))
# 29, 31, 33, 35, 69 and 71: both hands go the same way
# from the old tip and the new hit. Keep each pair of flicks.
# At 43 and 72-74 the short brushes travel inward.
for n in e.c.notes:
    if n.kind != 'FLK': continue
    way = {29: 'L', 31: 'R', 33: 'R', 35: 'L', 43: 'R',
           69: 'L', 71: 'R', 72: 'R', 74: 'L'}.get(n.tick//384)
    if way: n.flick = way

# Align the last inner traces on the leftward sweeps so
# that both hands still have room for the final movement.
e.place(29.25, 7, 6, 4)
e.place(35.25, 6, 5, 5)
# 41: the two fine inner curves are only a drawing.
# 49: each ordinary tap leads into a traced hold in 39 ms.
# Follow the sweep once and keep the original alternating lifts.
for g in e.source.longs:
    if g.kind != 'GUIDE': continue
    if g.tick//384 in (28, 30):
        for z in trail(g): e.c.crushes.remove(z)
    if g.tick//384 == 41: e.c.crushes.extend(trail(g))
for m, x, y in ((49, 12, 8), (49.25, 4, 0), (49.5, 12, 8), (49.75, 4, 0)):
    l = e.long(m + 1/32, y)
    e.cut(m, x)
    l.kind = 'SLD'
    l.points.insert(0, (e.t(m), x, 4, True))

# 50: the left release continues as sixteen consecutive
# up traces. Keep them in the outer lane above that release.
# Leave the right hand's taps visible and land the final
# action at 51 without a plate covering the next chord.
e.c.lines.clear()
e.clear(50, 51.0625, ('FLK',))
e.line(50, 1, 51)
e.action_span(51, 0, 3)
for n in e.source.notes:
    if n.trace and e.t(50) < n.tick < e.t(51):
        x, w = span(n.cell, n.width)
        # Follow the alternating widths up to the next free
        # lane. The chord at 51.125 reaches key 3.
        edge = 8 if n.tick < e.t(50.8125) else 4
        if n.tick == e.t(50.9375): edge = 3
        e.plates((n.tick/384, x, min(w, edge - x), 5))

# 52 and 53: the returning taps are inside the last bend.
for m in (52.75, 53.75): e.kind(m, 6, 'CHR')
# 73: protect the hold beside the last inward flick.
e.long(73, 12).ex = True
# 63 and 75: keep the right-hand lifts above the left hits.
for m in (63.625, 75.5, 75.625): e.air(m, 10, 'AUR')

# 67: the other hand is already following the jogs in
# the middle. Sweep across it four times without a new
# held head or an AIR line. Leave the pauses at each edge.
e.clear(67, 67.875)
e.c.longs = [l for l in e.c.longs if l.tick//384 != 67]
for n in e.source.notes:
    if n.trace and n.tick//384 == 67:
        way = 'R' if n.tick % 192 < 96 else 'L'
        e.add('FLK', n.tick/384, *span(n.cell, n.width), flick=way)

# 17, 39 and 47: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((17.75, 9, 12), (39.75, 3, 0), (47.75, 11, 8)):
    e.line(m, x, m+0.25, y)
# 18: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(18, 0, 18.25, 0)
# 26: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(26, 0, 26.25, 0)
# 27: keep the left hand up from the flick to the next slide while the
# right takes the intervening tap.
e.line(27.75, 0, 28, 3)
# 48: keep the left hand up from the slide release to the next slide
# while the right follows the long note.
e.line(48, 0, 48.25, 0)
# 48 and 49: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x, y in ((48.25, 12, 8), (48.5, 4, 0), (48.75, 12, 12), (49, 4, 4), (49.5, 0, 4)):
    e.line(m, x, m+0.25, y)
# 54: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(54.875, 11, 55.125, 12)
save(e, 566, 30)
