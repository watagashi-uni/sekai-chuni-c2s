"""ネクラチューンサーカス MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])
# 6-12, 18, 22, 26-33 and 83-86: a gold tap starts a headless
# strip. It is the gold head, never an extra strike over it.
for m, k in ((6.25, 7), (8.25, 7), (10.25, 7), (12.25, 7), (18, 12), (22, 2),
             (83.25, 6), (83.75, 1), (84.25, 6), (85.25, 8), (85.75, 13)):
    e.cut(m, k)
    e.long(m, k).ex = True
for start_m in (26, 30):
    for i in range(6):
        m = start_m + i / 2
        l = next(l for l in e.c.longs if l.tick == e.t(m))
        e.cut(m, l.points[0][1])
        l.ex = True
        # 26-29, 30-33: each wide plain trace includes the two or three
        # keys already held, right through the handoff to the next strip.
        if i < 5: e.clear(m + .5, m + .51, ('FLK',))
# 17: the shrinking left traces are a rub. Restore the narrowest one.
# As the slide steps left, lift on the four right ups and widen to the
# full field. The right hand lands on the gold head at 18.
e.add('FLK', 17.375, 0, 4)
e.up_run(17.5, 17.875, 4)

# 3-13, 47-65, 91-113 and 115-124: follow each short swipe, including
# both halves of a paired inward stroke, instead of pointing out by default.
# A two-key trace 15 ms in is still part of that rub.
for g in source.longs:
    if g.kind != 'GUIDE' or g.last - g.tick > 72: continue
    m = g.tick / 384
    if m in (21.75, 25.75, 29.75, 55.75, 103.75) or 75.7 < m < 76: continue
    a, b = (x + w / 2 for _, x, w, _ in (g.points[0], g.points[-1]))
    for n in e.c.notes:
        if not g.tick < n.tick <= g.last or n.kind not in ('TAP', 'FLK'): continue
        if not any(t.trace and t.tick == n.tick and span(t.cell, t.width) == (n.cell, n.width)
                   for t in source.notes): continue
        x = a + (b - a) * (n.tick - g.tick) / (g.last - g.tick)
        if abs(n.cell + n.width / 2 - x) < 1.1:
            n.kind, n.flick = 'FLK', 'R' if b > a else 'L'

# 21, 25, 29, 55 and 103: four steps in 30 ms on each side, both
# hands fanning out (in at 29). Space the outward steps evenly and
# taper the inward pair to the common two-key trace. Mirror both edges.
for m in (21.75, 25.75, 29.75, 55.75, 103.75):
    e.clear(m, m + .04)
    left = [(0, 4), (2, 4), (4, 3), (6, 2), (7, 2)] if m == 29.75 else [(4 - i, 4) for i in range(5)]
    for side in (0, 1):
        e.slide(*((m + i/128, 16 - x - w if side else x, w)
                  for i, (x, w) in enumerate(left)), ex=True)

# 34-39 and 67-72 have genuine stacked heads and swipes. Keep each
# widening strip at full size so the next finger can join on the outside.
# 37, 41 and 88: the pickup is a tap on the floor. Mirror the two inward
# sweeps and keep the long diagonal beside the moving strip at 88 and 89.
e.c.lines = [l for l in e.c.lines if l.points[0][0] not in {e.t(m) for m in (37.25, 41.25, 88.25)}]
for m, a, b in ((37.25, 0, 5), (41.25, 11, 5), (88.25, 0, 13), (89.25, 0, 13)):
    end = m + (.25 if m < 42 else .625)
    n, tail = e.note(m, a), e.note(end, b)
    e.slide((m, a, n.width), (end, b, tail.width), ex=m == 89.25)
    e.cut(m, a)
    e.cut(end, b)

# 46.5: the gold sweep passes the other hand at 46 2/3 and turns
# back from the right edge. Keep it continuous through the two-key trace.
e.clear(46.5, 47)
out = e.long(46 + 17/24, 10)
out.points[:0] = [(t.tick, *span(t.cell, t.width), True)
                  for t in source.notes if e.t(46.5) <= t.tick < out.tick]
# The other curve steps two keys left where the judged and headless
# parts join. Restore the previous endpoint just before the step.
e.long(46.5, 14).points.insert(1, (e.t(46 + 2/3) - 2, 7, 4, False))

# 59.75 and 107.75: the guides cross and return, once across the
# whole field and twice partway. Keep both trajectories, including the
# shared centre, and lift both hands on the actual up flicks.
for m, turns, span_keys, gold in ((59.75, 2, 11, 1), (107.75, 4, 8, 0)):
    e.clear(m, m + .26)
    if m == 59.75: e.drop(m, 1)
    for side in (0, 1):
        pts = []
        for i in range(turns + 1):
            x = span_keys if i % 2 else 0
            pts.append((m + i / (4 * turns), 11 - x if side else x, 5))
        e.slide(*pts, ex=side == gold, air='AIR')

# 63.75: the guide breathes in and out on every 32nd. One hand can stay
# down through all eight changes and take the real lift at 64.
e.clear(63.75, 64.01)
e.slide(*((63.75 + i/32, 3 if i % 2 else 1, 10 if i % 2 else 14)
          for i in range(9)), air='AIR')

# 65.5 and 113.5: two gold hits, then a zigzag through 32 traces.
# Start it on the right hit, 15 ms before the first trace. Both hands
# cannot lift at the pickup. Follow the sweep to the full-width up flick.
for m in (65.5, 113.5):
    l = e.long(m + 1/64, 10)
    e.cut(m, 12)
    l.points.insert(0, (e.t(m), 9, 7, True))
    l.ex, l.air = True, 'AIR'

# 70.5: the free hand reverses on the left, then brushes the new head.
e.note(70.75, 4).flick = 'R'
e.long(71, 13).ex = True
# 75.742: the narrowing centre and two outer flashes are visual only
# during the speed jump. Trace them at their original ticks.
for l in source.longs:
    if e.t(75.74) <= l.tick <= e.t(75.75): e.c.crushes.extend(trail(l))
# m75.75: both trace ends have a run of stationary traces
# on their own keys 30 ms later. Stay down through the flash
# and lift both hands together on the final ups at m76.
e.clear(75.77, 76.01)
for x in (0, 11):
    l = e.long(75, x)
    # Show where the held trace run takes over and its halfway beat.
    l.points[-1] = (*l.points[-1][:3], True)
    l.points.append((e.t(75.875), x, 5, True))
    l.points.append((e.t(76), x, 5, True))
    l.air = 'AIR'
# 82: the alternating gold strikes on top of the full strip are real.
e.long(82, 7).ex = True

# 86.5: a full tap shrinks by steps under one hand, leaving the
# opposite tap at 87. Show each change after its trace, not four rubs.
e.clear(86.5, 87, ('TAP', 'FLK'))
e.cut(87, 8)
e.slide((86.5, 0, 16), (86.5 + 1/384, 1, 14, False), (86.625, 1, 14),
        (86.625 + 1/384, 3, 10, False), (86.75, 3, 10),
        (86.75 + 1/384, 4, 8, False), (86.875, 4, 8),
        (86.875 + 1/384, 5, 6, False), (87, 5, 6))

# 95: both half-width up traces are the lift from one full tap.
# 105 and 109: one half goes up, the other hand swipes from the
# centre. Give the swipe its own pickup instead of a one-key remnant.
e.clear(95, 95.01)
for x in (0, 8): e.add('CHR', 95, x, 8, air='AIR')
for m, x in ((105, 0), (105.25, 8), (109, 8), (109.25, 0)):
    e.clear(m, m + .01)
    e.add('CHR', m, x, 8, air='AIR')
    e.add('CHR', m, 5 if x else 8, 3)
# 111.5: both arrows run straight into rightward swipes. Keep the
# hands down for these, just like 111 and 111.25.
for k in (1, 9): e.air(111.5, k, '')

# 6, 9, 13 and 69: centred arrows alternate hands. At 254 BPM each
# hand has two beats to come back, even where the whole field is lit.
for m, k, air in ((6.5, 7, 'AUL'), (9, 5, 'AUR'), (9.25, 5, 'AUL'), (9.5, 5, 'AUR'),
                  (9.75, 5, 'AUL'), (13, 5, 'AUL'), (13.25, 5, 'AUR'), (13.5, 5, 'AUL'),
                  (69.25, 13, 'AUR'), (69.75, 13, 'AUR')): e.air(m, k, air)
# 29: the right strip lifts with the centre, before the pair at 29.5.
# 33: the middle tap goes up with the right key at 33.25 instead.
e.long(28.5, 14).air = 'AIR'
# 96 and 100: a beat is 236 ms. Lift on alternate accents while the
# other hand taps the eighths. At 81 the right starts the three taps.
for m in (96, 96.5): e.air(m, 13, 'AUR')
for m in (100, 100.5): e.air(m, 1, 'AUL')

# 21 and 25: alternate the slide releases over the rests, starting on
# the right.
for m, x in ((21, 8), (25, 0)):
    e.line(m, x, m+0.25, x)
# 27 and 31: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x, y in ((27.25, 9, 13), (31.25, 3, 0)):
    e.line(m, x, m+0.25, y)
# 74-76 and 116-120: keep both hands up from the lifts to the next pair
# of hits.
for m, x, y in ((74.75, 3, 0), (74.75, 11, 11), (76, 0, 0), (76, 11, 9), (116.875, 0, 0),
                (116.875, 11, 11), (120.875, 0, 0), (120.875, 9, 11)):
    e.line(m, x, m+0.25, y)
# 88: keep the left hand up from the flick to the next slide while the
# right follows the long note.
e.line(88, 0, 88.25, 0)
# 90: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((90, 0, 3), (90.375, 11, 8)):
    e.line(m, x, m+0.25, y)
# 114, 116 and 118: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((114.5, 3, 3), (114.75, 8, 11), (116.5, 8, 8), (118.5, 8, 8), (118.75, 3, 0)):
    e.line(m, x, m+0.25, y)

# 103.125: start on the right tip and alternate across the four flicks.
# The left takes the wide final up before both hands return to centre.
for m in (103.125, 103.375):
    e.air(m, 7, 'AUR')

# 56 and 60: two pairs of outward strokes, each followed by a hit on
# the same four keys 89 ms later. Mirror the protection with the
# phrase.
for m, x in ((56.375, 0), (56.75, 12), (60.375, 12), (60.75, 0)): e.kind(m, x, 'CHR')
save(e, 668, 34)
