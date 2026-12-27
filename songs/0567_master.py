"""結ンデ開イテ羅刹ト骸 MASTER"""
from song import *
from copy import copy
from draft import path, trail
e = start()
e.c.lines.clear()

# 4-16: flick along the fast pairs. The shorter path at 7
# shifts only four panels over a beat, under a stationary
# partner. Slide inwards on the ground through both pulses.
for m, way in ((6, 'L'), (10, 'L'), (12, 'L'), (14, 'R'), (16, 'R')):
    for k in (11, 12):
        e.note(m+k/24, 10 if way == 'L' else 5).flick = way
    if way == 'L':
        # Give the last inward stroke one more panel of travel.
        e.place(m+.5, 7, 6, 4)
e.cut(7, 12)
e.cut(7.25, 8)
e.glide(4, (7, 12), (7+1/12, 11), (7+1/6, 9), (7.25, 8))

# 11, 12, 15 and 16: carry the crossing hand up until
# it lands back on the outside. The other side stays down.
for m, x in ((11, 0), (12, 12), (15, 12), (16, 0)):
    if m in (12, 16):
        e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, x)

# 18-19: the fingers can stay in the middle while the picture
# shakes. Extend the incoming strip past the convergence,
# show the beats, and draw the tremor without new judgements.
e.clear(18, 20)
arm = e.long(17.5, 7)
arm.points.extend((n.tick, 7, 2, True) for n in e.source.notes
                  if e.t(18) < n.tick < e.t(20) and n.trace)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(18):
        for (t, x, w, _), (u, y, v, _) in zip(g.points, g.points[1:]):
            if t < u:
                e.c.crushes.append(Crush(t, x+w/2-.5, 1, 1, u-t, y+v/2-.5, 1, 1, 0, 'GRY'))

# 23 and 27: both real releases open onto the next pair.
for m, x, y in ((23.75, 0, 0), (23.75, 7, 12),
                (27.75, 5, 3), (27.75, 11, 11)):
    e.line(m, x, m+.25, y)

# 28-29: the two winding guides carry ground pulses at every
# reversal. Use their curves and rhythm, meeting at one tip.
e.clear(28, 30)
for src in e.source.longs:
    if src.kind == 'GUIDE' and src.tick == e.t(28):
        g = copy(src)
        g.points = [(*q[:3], True) for q in g.points if q[0] <= e.t(29.5)] + [g.points[-1]]
        e.c.longs.append(Long('SLD', path(g), ex=True))

# 37 and 46: lift on the right before the outside hold
# and at the start of the alternating series.
e.long(38, 12).ex = True
e.line(37.75, 11, 38, 12)
e.air(46, 11)

# 63: split the two halves of the same centre attack so
# the two fingertips can follow the arms out to their lifts.
for arm in e.c.longs:
    if arm.tick == e.t(63.5):
        x = 5 if arm.points[-1][1] == 0 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+3, *arm.at(arm.tick+3), False)]

# 64: all three trace heads continue a real attack 59-89
# ms earlier. Take the next attack opposite the previous
# tip, preserving the octave swings and all three releases.
e.clear(64, 64.75, ('FLK',))
for m, x, k, y in ((64, 8, 4, 3), (64.25, 0, 5, 7), (64.5, 8, 6, 0)):
    e.cut(m, x)
    arm = e.long(m+k/96, y)
    arm.ex = True
    arm.points.insert(0, (e.t(m), x, 8, True))

# 69: two taps with an unplayed inward flourish.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(69.5):
        e.c.crushes.extend(trail(g))

# 86: one rightward lift covers the trailing flashes.
# 87: protect the wide key beside the approaching left tip.
e.kind(87+5/12, 8, 'CHR')

# 87: the last tap is a real attack. Keep the fresh finger
# to the left of the held centre as the fan unfolds.
e.place(87.75, 4, 4, 3)
e.kind(87.75, 4, 'CHR')

# 31-37: bring each raised hand back on its next tap after the gap.
for m, x, y in ((31.5, 4, 5), (33.25, 8, 1), (33.5, 9, 3), (33.75, 11, 4), (35.25, 5, 4), (35.5, 4, 3),
                (35.75, 3, 1), (37.25, 8, 1)):
    e.line(m, x, m+1/6, y)
# 37: carry the right flick straight up to the next tap.
e.line(37.5, 9, 37+2/3, 3)
# 39, 40 and 41: sustain the slide releases over the long notes on the
# other side. Land on the next tap for that hand.
for m, x in ((39, 0), (40.5, 9), (41.5, 12)):
    e.line(m, x, m+1/6, x)
# 65: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(65.75, 4, 66, 0)
e.line(65.75, 8, 66)
save(e, 567, 29)
