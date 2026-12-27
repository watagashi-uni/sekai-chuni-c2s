"""プラネットヒーロー MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# 8-11, 31, 38-39, 57, 62-63, 66 and 74: a lift on one side
# leaves the other hand free to brush inwards. Follow the actual
# travel of each burst, even before it crosses the centre.
for m, length, way in (
        (8.875, 12, 'L'), (9.125, 12, 'L'), (10.875, 12, 'R'), (11.125, 12, 'R'),
        (31.375, 48, 'R'), (38.875, 12, 'L'), (39.125, 12, 'L'),
        (57, 12, 'L'), (57.25, 12, 'L'),
        (62, 72, 'L'), (62.5, 72, 'R'), (63, 96, 'L'),
        (63.25, 96, 'L'), (66.5, 48, 'L'), (66.6875, 48, 'R'),
        (74.875, 12, 'R'), (75.125, 12, 'R')):
    for n in e.c.notes:
        if n.kind == 'FLK' and e.t(m) < n.tick <= e.t(m) + length: n.flick = way
# 63.25 and 77.875-78.75: even a narrow critical trace between
# the start and finish of a rub stays part of that motion.
n = e.note(63.25, 4)
n.kind, n.flick = 'FLK', 'L'
for i, way in enumerate('LRLRRLRL'):
    m = 77.875 + i / 8
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m) + 12: n.kind, n.flick = 'FLK', way

# 13 and 14: the free hand brushes in from the previous end while
# its partner starts on the outer edge. At 14 it travels left.
e.note(14 + 1/64, 8).flick = 'L'

# 10.5, 38.5, 74.5 and 94: one gold tap opens into two curves.
# Give each hand its half of the tap, returning to the full starting
# width immediately. At 15 the two-key centre trace feeds both arcs.
for m in (10.5, 38.5, 74.5, 94):
    e.cut(m, 7)
    for l in e.c.longs:
        if l.tick != e.t(m): continue
        t, x, w, _ = l.points[0]
        a = x if l.points[-1][1] == 0 else x + w//2
        l.points[:1] = [(t, a, w//2, True), (t + 1, x, w, False)]
        l.ex = True
# m15: both exits already reach the two-key trace. Carry the
# hands straight onto the two headless curves 19 ms later,
# giving each of them its own half of the centre.
for x, y, side in [(4, 6, 0), (9, 8, 11)]:
    tail = e.long(15, x, end=True)
    arc = next(l for l in e.c.longs if l.tick == e.t(15+1/64) and l.points[-1][1] == side)
    # Reach the shared trace without a second blue bar just
    # six ticks after the release.
    start = e.t(14.5 if side == 0 else 14.75)
    u, w = tail.at(start)
    tail.points = [q for q in tail.points if q[0] < start]
    for i in range(10):
        t = start + round((arc.tick-start)*i/10)
        f = ((t-start)/(arc.tick-start))**2
        tail.points.append((t, u+(y-u)*f, w+(2-w)*f, False))
    tail.points += [(arc.tick, y, 2, True)] + arc.points[1:]
    tail.air = arc.air
    e.c.longs.remove(arc)

# 35.125: the sweep rests on the left for its last two steps.
# Preserve the matching motion on the right with its real final lift.
e.clear(35.125, 35.25)
e.drop(35.21875, 2)
e.slide((35.125, 5, 6), (35.15625, 3, 5, False), (35.1875, 1, 6, False),
        (35.21875, 0, 5, False), (35.25, 0, 5))
# 35, 64 and 71: PJSK actually flicks at the end of these sweeps.
for m, k, air in ((35.5, 14, 'AIR'), (64, 13, 'AUR'), (71, 12, 'AUR'),
                  (71.25, 1, 'AIR'), (71.5, 13, 'AIR')):
    e.long(m, k, end=True).air = air
# 56.25 and 56.75: the left hand sweeps from a gold tap in 56 ms
# while the right lifts. Keep all three steps in the motion.
for m in (56.25, 56.75):
    e.clear(m, m + .05)
    e.slide((m, 0, 5), *((n.tick / 384, *span(n.cell, n.width), n.tick == e.t(m) + 18)
            for n in source.notes if n.trace and e.t(m) < n.tick <= e.t(m) + 18), ex=True)

# 52.25, 53.25 and 76: the two curves meet across the field.
# Stay down through the full-width turn instead of reattacking it.
for m in (52.25, 53.25, 76): e.long(m, 8, end=True).air = ''

# 57.5 and 67.5: two and four descending guides respectively across
# a moving strip. At each reset PJSK gives the outgoing end and next
# pickup together. Keep the step within two ticks. The other hand
# stays on its original curve and both lift at the end.
for start_m, count, air in ((57.5, 2, 'AIR'), (67.5, 4, 'AUL')):
    e.clear(start_m, start_m + count/8 + .01)
    if start_m == 57.5:
        sweep = Long('SLD', [(e.t(start_m), 12, 4, True)], ex=True)
        e.c.longs.append(sweep)
    else:
        sweep = e.long(67, 7)
    for i in range(count):
        m = start_m + i/8
        if i:
            t, x, w, _ = sweep.points[-1]
            # At 67.875 the middle strip covers the new pickup.
            # At the other joins it covers the departing trace.
            late = m == 67.875
            sweep.points[-1] = (t if late else t - 2, x, w, late)
            g = next(g for g in source.longs if g.kind == 'GUIDE' and g.tick == t)
            sweep.points.append((t + 2 if late else t, *span(*g.points[0][1:3]), not late))
        for j in (1, 2, 3):
            t = e.t(m) + j*16
            n = min((n for n in source.notes if n.trace and n.tick == t), key=lambda n: n.cell)
            sweep.points.append((t, *span(n.cell, n.width), j == 3))
    sweep.air = air

# 67, 84 and 87.375: the full gold tap lifts on the exposed edge.
# Its other side starts a headless strip, with no extra attack on top.
for m, x, w in ((67, 12, 4), (84, 0, 8), (87.375, 5, 11)):
    e.place(m, 7, x, w)
    e.long(m, 10 if m == 84 else 4).ex = True

# 71.75: both guides cross and return in a quarter. Keep the pair
# together through the shared centre and make room for both new heads.
e.clear(71.75, 72)
for x in (0, 11):
    e.slide((71.75, x, 5), (71.875, 11 - x, 5), (72 - 5/384, x, 5), ex=x == 11)
    e.long(72, x).ex = True

# 79.25 is too close to the next double lift. At 87 the right hand
# can lift on the first and last of the three accents, 450 ms apart.
e.air(87, 12, 'AUR')
# 92.25 and 92.75: the side flicks cross an actual held strip.
# At 93 the strip releases directly into the next leftward rub.
# Only the outer tap lifts here and again at 93.25.
e.long(93, 10, end=True).air = ''
e.air(93.25, 8, '')
# 95-98: the tiny pulses open into a pair of interleaved glitches.
# Preserve their meeting at 97.875 and the final narrowing at 98.125.

# 56: the free hand takes three traces to the right each time
# the opposite curve lifts. Keep the two attacks and both lifts.
for m in (56.25, 56.75): e.swipe(m, 1, 'R', head='CHR')

# 60 and 64: three separate pickups, each followed by two plain
# traces. Slide to the middle step and release without rubbing
# across the 16ths that start beside the last tip.
for m, start, mid, end in ((60, 12, 9, 7), (60.1875, 1, 4, 7), (60.375, 11, 8, 5),
                           (64, 5, 3, 0), (64.1875, 7, 9, 12), (64.375, 5, 3, 0)):
    e.cut(m, start)
    e.cut(m + 1/16, mid)
    e.cut(m + 1/8, end)
    e.glide(4, (m, start), (m + 1/16, mid), (m + 1/8, end))

# 90.5: the gold guide fans out right up to the other hand's tap.
# Follow its two edges and keep the offbeat tap and the 16ths after it.
e.cut(90.5, 1)
e.clear(90.5625, 90.8125, ('FLK',))
e.slide((90.5, 0, 3), (90.625, 3, 5), (90.75, 5, 8), ex=True)

# 16 and 81: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((16, 8, 12), (81.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 28: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(28.875, 8, 29.25, 12)
# 30: keep the left hand up from the slide release to the next tap
# while the right takes the intervening tap.
e.line(30, 0, 30.375, 0)
# 57: hold both slide releases up to the next chord.
e.line(57.75, 0, 58, 0)
e.line(57.75, 9, 58, 12)
# 79: open out from the paired flicks to the next chord.
e.line(79.375, 0, 79.625, 0)
e.line(79.375, 8, 79.625, 12)
save(e, 588, 33)
