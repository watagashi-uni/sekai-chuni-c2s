"""ノーモアフィクション MASTER"""
from song import *
from draft import span
e = start()

# 0-1: the offset pickups and the two parallel strokes are on
# the ground, with the middle traces on the same moving hand.
e.c.lines.clear()
# The tiny guide stubs in 4-9 and 34-82 are superseded by the
# moving traces below. Avoid drawing a stationary edge on top.
e.c.crushes.clear()
e.clear(0, 1.6)
e.glide(3, (0, 1), (.125, 4), (.1875, 7), (.25, 9), ex=True)
e.glide(3, (.375, 1), (.625, 1), (.75, 4), (.875, 7), ex=True)
e.glide(3, (.625, 7), (.75, 9), (.875, 12), ex=True)
e.glide(3, (1.125, 4), (1.1875, 7), (1.25, 9), ex=True)
for m, x, w in ((1.375, 1, 3), (1.5, 7, 2), (1.5, 12, 3)):
    e.add('CHR', m, x, w)

# 3: both gold hits open into the same full-width trace as the
# scroll jumps. Follow both edges instead of just the left one.
e.cut(3.5, 13)
l = e.long(3.5, 1)
l.ex = True
e.c.longs.append(Long('SLD', [(t, round(16-x-w, 3), w, v)
                               for t, x, w, v in l.points], ex=True))

# 4-9: after a short stub the same guide still has one or two
# slow pulses and a final up. Carry all of them to the release.
for m, xs in ((4.5, (12, 9, 7, 4)), (5.5, (0, 3, 5)),
              (8.5, (0, 3, 5, 8)), (9.5, (12, 9, 7))):
    e.drop(m, xs[0])
    e.clear(m, m+.4, ('FLK',))
    e.glide(4, *((m+i/8, x) for i, x in enumerate(xs)), air='AIR')

# 11: the left gold tap feeds a short travelling up. Do not
# put an isolated two-key tap between two flicks.
e.cut(11.5, 0)
e.clear(11.625, 11.8)
e.slide((11.5, 0, 5), (11.625, 4, 3), (11.6875, 7, 3),
        (11.75, 9, 3), air='AIR', ex=True)

# 14: both short flicks run right, into the next two hold heads.
# A wide swipe may brush either head before the next real strike.
for x in (4, 10):
    e.note(14.4375, x).flick = 'R'
for x in (7, 12):
    e.long(14.5, x).ex = True

# 20, 65-66: use the gold tap once at the head of the silent arm.
for m, x in ((20, 1), (65.25, 9), (65.75, 9), (66.5, 6)):
    e.cut(m, x)
    e.long(m, x).ex = True

# 27: a shallow, wide, overlapping trace closes towards the middle.
e.cut(27.5, 10)
e.clear(27.55, 27.7)
e.slide((27.5, 8, 8), (27.5625, 7, 6), (27.625, 5, 6), ex=True)

# 34-35: a half-bar run of eight slow steps reaches the left up.
# Preserve the alternating paired ups which follow it.
e.drop(34.5, 11)
e.clear(34.5625, 35.51, ('FLK',))
e.glide(5, *((34.5+i/16, x) for i, x in enumerate((11, 10, 8, 7, 5, 4, 3, 1, 0))),
        air='AIR', ex=True)
for m, x in ((35.25, 11), (35.5, 0)):
    e.add('CHR', m, x, 5, air='AIR')

# 36-50 and 72-82: at 89 ms per step the traces overlap enough
# to follow in a single motion. Retain the exact turns and the
# independent taps under the other hand. Only marked ends lift.
for b in (36, 38, 40, 41, 42, 44, 46, 48, 49, 50, 72, 73, 74, 78, 80, 81, 82):
    m = b + (.25 if b in (41, 42, 73, 74) else .375)
    tr = [n for n in e.source.notes if n.trace and e.t(m) < n.tick < e.t(b+.88)]
    xs = [span(n.cell, n.width)[0] for n in tr]
    x = (0 if xs[0] == 3 else (12 if b == 38 else 11))
    w = 4 if b in (36, 38) else 5
    if b in (42, 74):
        l = e.long(m, x, end=True)
        l.points.extend((n.tick, a, w, True) for n, a in zip(tr, xs))
        if tr[-1].flick: l.air = 'AIR'
    else:
        e.drop(m, x)
        e.glide(w, (m, x), *((n.tick/384, a) for n, a in zip(tr, xs)),
                air='AIR' if tr[-1].flick else '')
    e.clear(m, b+.88, ('FLK',))

# 36-39, 44-45 and 70-77: the 22 ms trace heads are reached from
# the outside tap in the other hand, never from the adjacent lift.
for m in (36.875, 37.125, 38.875, 39.125, 44.875, 45.125,
          70.875, 71.125, 76.875, 77.125):
    l = next(l for l in e.c.longs if l.tick == e.t(m)+6)
    g = next(n for n in e.source.notes if n.trace and n.tick == e.t(m)+3)
    n = next(n for n in e.c.notes if n.tick == e.t(m) and not n.air)
    e.c.notes.remove(n)
    l.kind = 'SLD'
    l.points[:0] = [(n.tick, n.cell, n.width, True), (g.tick, *span(g.cell, g.width), False)]
    l.ex = n.kind == 'CHR'

# 52: the rapid left sweep ends at a trace-headed hold. Keep
# contact through it without striking on the left a second time.
a, b = e.long(52, 12), e.long(52.28125, 0)
e.clear(52.23, 52.28, ('FLK',))
a.points.append((e.t(52.25), 5, 6, True))
a.points.extend(b.points)
e.c.longs.remove(b)

# 52-57: original taps feed stationary upward traces. Start on the
# floor, then keep the first up through all further pulses. The
# opposite hand plays the stairs or holds a curve. Leave the
# arm up for 536 ms without three successive 179 ms actions.
for m, x, w in ((52.75, 11, 5), (55.5, 0, 4), (56.75, 0, 5)):
    e.cut(m, x)
    y, z = (5, 6) if m == 55.5 else (x, w)
    e.cut(m+.5, y)
    if x == y:
        e.hold(m, m+.125, x, w)
    else:
        e.slide((m, x, w), (m+.03125, y, z), (m+.125, y, z))
    e.line(m+.125, y, m+.5)
# 53 and 57: keep the three separated flicks in sweep order.
for n in e.c.notes:
    if n.kind == 'FLK' and n.tick//384 in (53, 57):
        n.flick = 'R' if n.tick < e.t(54) else 'L'
# 54: both side taps lead directly into the outward curves. The
# centre arm's repeated ups occupy a clear gap after the double
# lift. Each plate corresponds to one of the three upward traces.
e.cut(54, 10)
e.cut(54.125, 4)
e.clear(54.62, 54.89)
e.line(54.5, 7, 54.875)
e.plates(*[(t, 7, 2, 5) for t in (54.625, 54.75, 54.875)])

# 62-63: one slow ground zigzag, alternating sides around the
# other hand's centre ups. Only the last trace lifts.
e.cut(62, 1)
e.clear(62.125, 63.83, keys=(0, 16), kinds=('FLK', 'CHR'))
e.glide(3, *((62+i/8, x) for i, x in enumerate((1, 4, 7, 9, 12, 9, 7, 4, 1, 4, 7, 9, 12, 9, 7))), air='AIR')

# 2, 72 and 78: sustain the slide releases over the offbeats on the
# other side. Land on the next hit for that hand.
for m, x, y in ((2, 0, 0), (72.625, 11, 12), (78.625, 11, 11)):
    e.line(m, x, m+0.25, y)
# 7 and 76: keep both hands up from the lifts to the next pair of hits.
for m, x, y in ((7.75, 3, 0), (7.75, 11, 12), (76.25, 0, 0), (76.25, 8, 11)):
    e.line(m, x, m+0.25, y)
# 11 and 63: carry the right slide releases across the gaps to the next
# taps.
for m, x, y in ((11.75, 9, 12), (63.75, 7, 7)):
    e.line(m, x, m+0.25, y)
# 39: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(39.5, 0, 39.75, 0)
# 43: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(43.5, 0, 43.75, 4)
# 73: keep the left hand up from the slide release to the next tap
# while the right takes the two taps.
e.line(73.5, 0, 73.875, 4)

# 24.5 and 26.5: press the middle of the chord to sweep out onto the
# arc. Keep the tap at the opposite edge independent.
e.lead_in(24.5, 5, 6, 8)
e.lead_in(26.5, 5, 6, 3)
save(e, 810, 30)
