"""パメラ MASTER"""
from song import *
from draft import approach, path, trail
e = start()
e.c.lines.clear()

# 5-8 and 17-24: the stationary columns are contact pulses. Hold
# the same three keys and show the original rhythm on each strip.
for a, x, count in ((5, 1, 8), (7, 12, 5), (17.125, 1, 16), (21.125, 12, 15)):
    for j in ((0, 4) if a == 7 else range(count)): e.cut(a + j/4, x)
    e.slide(*((a + j/4, x, 3) for j in range(count)), ex=a > 17)

# 8: lift centrally off the short strip, once more on each up trace.
# The other hand can land the two taps beside that line.
e.clear(8.25, 8.51, ('FLK',))
e.line(8, 7, 8.5)
e.plates((8.25, 5, 6, 5), (8.5, 5, 6, 5))

# 17 and 21: the tap and guide feed the vibrating arc. Don't retrigger
# the trace head. Keep its movement, pulses and final up flick.
for m, x, k in ((17.625, 12, 10), (21.625, 1, 5)):
    e.cut(m, x)
    e.clear(m, m + .125, ('FLK',))
    e.long(m + .125, k).points.insert(0, (e.t(m), x, 3, True))

# 25.25: the left release covers the left half of the wide gold hit.
# Use the other half for the headless arc, without a third attack.
e.cut(25.25, 6)
e.long(25.25, 9).ex = True

# 39-40: keep the full-width backdrop over the moving gold accents.
# The last left accent supplies the headless strip.
e.c.crushes.extend(trail(next(g for g in e.source.longs if g.tick == e.t(39.125))))
e.long(40, 1).ex = True

# 45, 49, 61 and 65: each gold attack moves for 51 ms before joining
# the curve via a contact head. Put the attack on the continuous strip.
for m, k in ((45, 11), (45.25, 4), (49, 4), (49.25, 11),
             (61, 4), (61.25, 11), (65, 11), (65.25, 4)):
    n = e.note(m, k)
    e.cut(m, k)
    e.clear(m + .01, m + .025)
    l = e.long(m + 1/32, k)
    l.points.insert(0, (e.t(m), n.cell, n.width, True))
    l.ex = True

# 53-55: the small side-to-side motions run alongside alternating
# lifts. Follow their actual turns and change hands at the break.
e.cut(53, 12)
e.clear(53, 55.75, ('FLK',))
e.glide(3, (53, 11), (53.125, 8), (53.25, 11), (53.5, 5), (53.625, 8))
e.glide(3, (53.75, 3), (54, 8), (54.125, 5), (54.375, 11), (54.75, 3), ex=True)
e.glide(3, (55.125, 11), (55.5, 3), (55.6875, 4), ex=True)
e.line(54.75, 12, 55.125, 12)

# 66 and 74: the main strip crosses the centre on the beat. The
# other hand sweeps across it in 51 ms. Keep the edge flicks and take
# the centre trace on the existing relay, not a head three ticks early.
for m, start, way in ((66, 0, 'L'), (74, 11, 'R')):
    e.drop(m + 90/384, 12 if m == 66 else 1)
    second = e.long(m + 93/384, 7)
    first = e.long(m, start)
    first.points.extend(second.points[1:])
    e.c.longs.remove(second)
    for n in e.source.notes:
        if n.trace and 0 < abs(n.tick - e.t(m + .25)) <= 6:
            e.add('FLK', n.tick/384, round(n.cell), 5, flick=way)

# 67: take the centre strike with two hands and follow the split.
for l in e.c.longs:
    if l.tick == e.t(67):
        l.points = approach(l.points, 5 if l.points[-1][1] == 0 else 8, 3, e.c.notes)
        l.ex = True

# 69 and 73: sweep outwards from the free side of the wide up trace.
# Keep the other hand on the strip and avoid rubbing at the common step.
for m, x, d in ((69.25, 3, 'L'), (73.25, 9, 'R')):
    n = e.note(m, 6)
    n.cell, n.width, n.flick = x, 4, d
e.long(71.875, 12, end=True).air = 'AIR'  # 71: both hands can lift before 72.

# 77-78: trace the final arc from the centre, stop on each of the two
# stationary pairs and draw the split after the closing double contact.
e.clear(77, 79)
for g in e.source.longs:
    if g.kind != 'GUIDE': continue
    if g.tick == e.t(77):
        pts = path(g) + [(e.t(77.5), 7, 2, True), (e.t(77.625), 4, 3, True),
                         (e.t(77.875), 4, 3, True)]
        e.c.longs.append(Long('SLD', pts, ex=True))
    if g.tick == e.t(78.5): e.c.crushes.extend(trail(g))
e.hold(78, 78.125, 9, 3, ex=True)
e.hold(78.25, 78.375, 4, 3, ex=True)
for x in (5, 8): e.add('CHR', 78.5, x, 3)

# 9: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(9, 0, 9.25, 3)
# 11, 15 and 27: sustain the flicks over the offbeats on the other
# side. Land on the next slide for that hand.
for m, x in ((11.75, 0), (15.75, 11), (27.75, 11)):
    e.line(m, x, m+0.25, x)
# 12, 16 and 28: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((12.25, 0), (16.25, 11), (28.25, 11)):
    e.line(m, x, m+0.25, x)
# 12, 16 and 28: sustain the flicks over the long notes on the other
# side. Land on the next slide for that hand.
for m, x, y in ((12.75, 0, 0), (16.75, 11, 12), (28.75, 11, 12)):
    e.line(m, x, m+0.25, y)
# 20: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(20.5, 9, 20.6875, 8)
# 24: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(24.5, 4, 24.6875, 5)
# 74: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(74.5, 8, 74.6875, 8)
save(e, 653, 30)
