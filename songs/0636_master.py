"""エクスプロウル MASTER"""
from song import *
from draft import span, trail
e = start()
e.c.lines.clear()

# 0.625: a small first sweep beside the right curve. Follow the tap
# to the last trace on a single contact.
e.clear(.625, .8)
e.glide(3, (.625, 7), (.6875, 5), (.75, 3))

# 15-22 and 52-58: the quick gold pairs are outward or inward swipes
# only 23 ms long. Don't require a second attack over the releasing hand.
for g in e.source.longs:
    m = g.tick / 384
    if g.kind != 'GUIDE' or g.last - g.tick != 6: continue
    if not (15.6875 <= m < 22.5 or 52 <= m < 58.5): continue
    x, w = span(*g.points[-1][1:3])
    n = e.note(g.last / 384, x)
    n.kind, n.flick = 'FLK', 'R' if x > g.points[0][1] else 'L'

# 22-27 and 58: the gold hits are already the starts of the headless
# strips. Link the real up flicks across the rests while the opposite
# hand holds still. Keep all the original pulses on the held side.
for m, x in ((22.75, 0), (24.5, 8), (25.5, 4), (26.5, 8), (27.5, 4), (58.75, 0)):
    e.cut(m, x)
    e.long(m, x).ex = True
for m, x in ((25, 5), (26, 9), (27, 5)): e.line(m, x, m + .5, x)

# 23 and 59: a broad strike starts the second ribbon. Follow the
# complementary shrinking edges and move between sides at their narrow
# ends. Preserve the brief jumps at 59, where the pattern repeats faster.
e.clear(23.125, 24.01)
e.slide((23.125, 0, 11), (23.25, 0, 8), (23.375, 0, 5), (23.5, 0, 3),
        (23.625, 13, 3), (23.75, 11, 5), (23.875, 8, 8), (24, 5, 11),
        ex=True, air='AIR')
e.clear(59.125, 60)
l = e.long(60, 9)
l.points[:0] = [(e.t(m), x, w, show) for m, x, w, show in (
    (59.125, 0, 11, True), (59.25, 0, 5, True), (59.3125, 0, 3, False),
    (59.3125 + 2/384, 13, 3, False), (59.375, 11, 5, True),
    (59.5, 5, 11, True), (59.625, 0, 11, True), (59.75, 0, 5, True),
    (59.8125, 0, 3, False), (59.8125 + 2/384, 13, 3, False), (59.875, 11, 5, True))]
l.ex = True

# 31: the paired outward flicks have 183 ms on both sides.
e.air(31.125, 4, 'AUL')
e.air(31.125, 11, 'AUR')

# 32 and 51.875: the centre hit is shared between the outward arms.
# Start them together on half the cap each, never over a third strike.
for m in (32, 51.875):
    e.cut(m, 6)
    for l in e.c.longs:
        if l.tick == e.t(m):
            l.ex = True
            l.points[0] = (l.tick, 5 if l.points[-1][1] == 0 else 8, 3, True)

# 33, 35, 69, 71: both traces follow the gold hand towards the middle,
# not the direction of the other hand's side flick.
for m, d in ((33.75, 'L'), (35.25, 'R'), (35.75, 'L'),
             (69.75, 'L'), (71.25, 'R'), (71.75, 'L')):
    for n in e.c.notes:
        if e.t(m) < n.tick < e.t(m + .04) and n.kind == 'FLK': n.flick = d

# 38-40, 74-75: follow the fast guide straight into the contact head,
# with no tiny tap on the way and no second press at the edge.
for m, x, k in ((38.875, 5, 12), (39.75, 4, 1), (74.875, 5, 12), (75.75, 5, 1)):
    e.cut(m, x)
    e.clear(m + .01, m + .03)
    l = e.long(m + 1/32, k)
    l.kind, l.ex = 'SLD', True
    l.points.insert(0, (e.t(m), x, 4, True))
n = e.note(39.5 + 1/64, 11)
n.kind, n.flick = 'FLK', 'R'

# 47: three independent attacks at the right lead down the guides to
# the left. Reach each trace on the ground, lifting only from the third.
for i in range(3):
    m = 47 + i/4
    e.cut(m, 12)
    e.cut(m + .25, 1)
    e.slide((m, 9, 7), (m + .125, 4 + i, 4), (m + .25, 0, 3 + i),
            air='AUL' if i == 2 else '')

# 51: carry the right lift until the arms close and sweep apart.
e.line(51, 13, 51.5)

# 63.75: follow the headless right stop from its gold side attack.
# Lift at release and flick back inwards over the next two traces.
e.cut(63.75, 10)
l = e.long(63.75, 10)
l.ex, l.air = True, 'AUR'
for n in e.c.notes:
    if e.t(64) < n.tick <= e.t(64.03125) and n.kind == 'FLK': n.flick = 'L'

# 66-67: hold the shaking strip with one hand. The six real up traces
# trace the arc in the air. Plates would cover the full-width
# slide throughout the turn. Keep the two full-width
# attacks after the strip releases, with their original lifts.
ups = [n for n in e.source.notes if e.t(66) < n.tick < e.t(67) and n.trace and n.flick == 'U']
e.clear(66, 67, ('FLK',))
e.add('FLK', 66.25, 3, 8, flick='L')
pulses = [(n.tick/384, *span(n.cell, n.width), 5) for n in ups[1:]]
e.line(66.25, 5, 66.875, via=pulses[:-1])
e.c.lines[-1].points[-1] = (e.t(66.875), 8, 8, 5, True)
e.long(66, 4).air = 'AIR'
e.air(67.125, 5)

# 68: both half-width traces are already caught by the two tips.
# Keep only the two silent guides that converge after release.
e.clear(68, 68.5)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(68): e.c.crushes.extend(trail(g))

# 4, 5 and 6: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((4.25, 0), (5.25, 9), (6.25, 0)):
    e.line(m, x, m+0.25, x)
# 4, 5 and 6: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((4.75, 0, 0), (5.75, 9, 12), (6.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 32: hold both slide releases up to the next chord.
e.line(32.25, 0, 32.5, 3)
e.line(32.25, 9, 32.5, 12)
# 37 and 74: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((37.75, 11), (74.25, 0)):
    e.line(m, x, m+0.25, x)
# 39 and 75: carry the right-hand flicks to the next hits while the
# left hand takes the long notes.
for m in (39.75, 75.75):
    e.line(m, 9, m+0.25, 12)
# 45: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(45.75, 8, 46, 9)
save(e, 636, 30)
