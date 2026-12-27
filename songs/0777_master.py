"""レグルス（REMIX） MASTER"""
from song import *
from draft import path, span, trail
e = start()
source = load_pjsk(sys.argv[1])

# m9.56. Left can take the first centre flick, right the second.
# The two outside hits swap hands with them.
e.air(9.5625, 7, 'AUL')

# m13, 30, 38-39, 51-53 and 76-77. Each gold tap starts the
# headless strip under it. Keep the six short holds separate.
for m, k in ((13.25, 14), (30.875, 2), (38.875, 12), (39.5, 3),
             (51.5, 2), (52.5, 5), (52.6875, 7), (53, 7),
             (53.1875, 10), (53.5, 5), (53.6875, 7),
             (76.875, 11), (77.5, 3)):
    e.cut(m, k)
    e.long(m, k).ex = True

# m18 and 20. The outside tap runs in to the headless curve
# in 50 ms. Follow its two traces without a second attack.
for g in source.longs:
    if g.kind == 'GUIDE' and g.tick // 384 in (18, 20):
        a, b = path(g)[0], path(g)[-1]
        n = e.note(g.tick/384, a[1])
        l = e.long(g.last/384, b[1])
        l.ex = n.kind == 'CHR'
        e.cut(g.tick/384, a[1])
        mid = e.note((g.tick+6)/384, 3 if a[1] == 0 else 11)
        e.c.notes.remove(mid)
        l.kind = 'SLD'
        l.points[:0] = [a, (mid.tick, mid.cell, mid.width, False)]

# m23 and 70. Both hands sweep in from the ends to the same
# centre, then separate. Keep every shake and the final lifts.
# At 70.75 the middle pair stays down between the two lifts.
for m in (23, 70):
    e.clear(m+.37, m+.41, ('FLK',))
    for g in source.longs:
        if not e.t(m+.38) < g.tick < e.t(m+.4) or not g.flick:
            continue
        left = g.flick == 'L'
        l = e.long(m+.375, 1 if left else 13, end=True)
        l.points.append(((e.t(m+.375)+g.tick)//2, 3 if left else 9, 4, False))
        l.points.extend(path(g))
        l.air = 'AU' + g.flick
    e.c.longs = [l for l in e.c.longs if not e.t(m+.38) <= l.tick < e.t(m+.4)]

def sweep(notes):
    pts = [(n.tick/384, *span(n.cell, n.width), False) for n in notes]
    e.slide(pts[0][:3], *pts[1:-1], pts[-1][:3], ex=True)

# m24-25. The four diagonal guides all start on plain gold
# hits. Keep the six traces of each pass on the ground.
e.c.lines.clear()
for g in source.longs:
    if g.kind == 'GUIDE' and g.tick // 384 in (24, 25):
        e.cut(g.tick/384, path(g)[0][1])
        e.cut(g.last/384, path(g)[-1][1])
        sweep([n for n in source.notes if n.tick == g.tick and not n.trace
               or g.tick < n.tick <= g.last and n.trace])

# m30.375. The right edge runs across the shaking slide to
# a left flick. Lift the shaking hand on the first up and
# the centre hand again on the last, with the middle hit down.
e.cut(30 + 152/384, 1)
l = e.long(30.1875, 9)
for n in source.notes:
    if e.t(30.375) < n.tick <= e.t(30.4) and n.trace:
        l.points.append((n.tick, *span(n.cell, n.width), bool(n.flick)))
l.air = 'AUL'
e.long(30.25, 7).air = 'AIR'

# m32.375. The other hand now sweeps right from the gold tap
# while the two-key centre hold opens up to the full field.
e.clear(32.37, 32.4)
sweep([n for n in source.notes if e.t(32.375) <= n.tick < e.t(32.4)])
l = e.long(32.25, 7)
l.kind = 'SLD'
for g in source.longs:
    if e.t(32.375) <= g.tick < e.t(32.4) and g.kind == 'SLD':
        l.points.extend(path(g)[1:])
e.c.longs = [q for q in e.c.longs if not e.t(32.38) <= q.tick < e.t(32.4)]

# m45.625. Keep the original right hit over the moving curve.
# m48-49. In the speed change the two halves of the hourglass
# open from the edges without new attacks. Trace the inner V.
for k in (0, 15):
    l = e.long(48, k)
    tail = e.long(49, k)
    l.points.append((tail.tick+2, *tail.points[0][1:3], False))
    l.points.extend(tail.points[1:])
    l.air = tail.air
    e.c.longs.remove(tail)
e.c.crushes.extend(trail(next(g for g in source.longs if g.tick == e.t(49) and g.ex)))

# m58-59. The two narrow runs overlap at the edges for one
# beat. Keep the turn in the second run, then start the final
# five-note sweep separately beside the up on the left.
e.clear(58.125, 59.5)
e.cut(59.5, 13)
run = [n for n in source.notes if e.t(58.125) <= n.tick <= e.t(59.5) and n.trace]
sweep(run[:11])
sweep(run[11:-5])
sweep(run[-5:])

# m62. The centre hold stays down until its up. The other
# hand follows the 24ths out and back twice across it.
e.clear(62.25, 63.01)
sweep([n for n in source.notes if e.t(62.25) <= n.tick <= e.t(63)])
for m, k in ((63.3125, 13), (63.5, 1)):
    # The side traces are already caught by the slide tails.
    e.cut(m, k)

# m68. Two short returns go around the swelling centre strip,
# then the centre hand leaves to the left. Run through the
# guides instead of striking their ends all over again.
e.clear(68.375, 68.9, ('FLK',))
for m, k in ((68.375, 4), (68.625, 13), (68.75, 2), (68.875, 7)):
    l = e.long(m, k, end=True)
    l.kind = 'SLD'
    for n in source.notes:
        if e.t(m) < n.tick <= e.t(m)+4 and n.trace:
            l.points.append((n.tick, *span(n.cell, n.width), n.tick == e.t(m)+4))
    if m in (68.625, 68.75):
        tail = e.long(m+4/384, l.points[-1][1])
        l.points.extend(tail.points[1:])
        e.c.longs.remove(tail)
    if m == 68.875:
        l.air = 'AUL'

# m78.375 and 78.875. The two wide centre accents really
# sit on top of the continuous S. Keep them independent.

# m86.75. Follow the left bend and return under the guide.
# Only the adjacent right key at 87 is a separate tap.
e.cut(86.75, 5)
e.clear(86.75, 87.01, ('FLK',))
e.c.longs.append(Long('SLD', path(next(g for g in source.longs if g.tick == e.t(86.75))), ex=True))

# m88-89. The two outer hits are the last true heads before
# the 10000x effect. Follow the steps of the dividing line,
# then let the last gold wedge take over the full width.
e.clear(88.125, 92.01)
e.c.longs = [l for l in e.c.longs if l.tick < e.t(88.5)]
left, right = e.long(88.125, 0), e.long(88.125, 14)
for g in source.longs:
    if e.t(88.5) <= g.tick < e.t(89.375):
        l = left if g.ex else right
        x, w = span(*g.points[0][1:3])
        if (x, w) != l.points[-1][1:3]:
            l.points.append((g.tick+2, x, w, False))
        l.points.append((g.last, x, w, True))
left.points.extend([(e.t(89.375)+2, 0, 16, False), (e.t(90), 4, 8, True)])

# m90-92. The full-width traces can all be held. The revolving
# bands underneath have neither heads nor releases. Preserve
# the entire pattern as outlines over that last held gesture.
left.points.append((e.t(90)+2, 0, 16, False))
for n in source.notes:
    if n.tick > e.t(90):
        left.points.append((n.tick, 0, 16, True))
for g in source.longs:
    if g.tick >= e.t(90):
        e.c.crushes.extend(trail(g, color='BLK' if g.ex else 'YEL'))

# 6: both hands rise on the chord. Land the left on the tap and let the
# right finish in the air.
e.line(6, 0, 6.1875, 4)
e.line(6, 9, 6.1875)
# 22 and 39: carry the right-hand flicks to the next taps while the
# left hand takes the long notes.
for m in (22, 39.5):
    e.line(m, 8, m+0.25, 12)
# 22, 30, 53 and 68: sustain the flicks over the long notes on the
# other side. Land on the next hit for that hand.
for m, x, y in ((22.5, 0, 0), (30, 12, 8), (53, 11, 9), (68, 3, 5)):
    e.line(m, x, m+0.1875, y)
# 24: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(24.75, 0, 24.9375, 4)
# 40 and 41: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((40, 0), (40.5, 12), (41, 0)):
    e.line(m, x, m+0.375, x)
# 57, 60 and 61: hold both lifts up to the next chord.
for m, x, y in ((57, 0, 5), (57, 11, 11), (60, 0, 3), (60, 9, 11), (61, 0, 0), (61, 11, 8)):
    e.line(m, x, m+0.25, y)
# 74: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(74.5, 11, 74.6875, 12)

# 30.75: take the middle up with the left between the right release and
# the right tap. Return to the outside head on the next double.
e.air(30.75, 5)
save(e, 777, 32)
