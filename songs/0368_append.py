"""アイムマイン APPEND"""
from song import *
from draft import drawing, span, stroke
e = start()
pjsk = load_pjsk(sys.argv[1])
# The characters use a 48-tick grid. A two-lane upright can be just
# four ticks long between horizontal bars (e.g. 49). Follow each
# narrow segment down its middle. Extend it into touching crossbars
# to close the boxes. Never join the two sides of an instant jump.
def lettering(strokes, color):
    uprights, bars = [], []
    for g in strokes:
        for (t, a, w, _), (u, b, v, _) in zip(g.points, g.points[1:]):
            if t >= u:
                continue
            if max(w, v) < 2.7 and (u - t >= 4 or max(w, v) < 1.4):
                uprights.append((t, a + w/2, u, b + v/2))
            else:
                x, y = min(a, b) + 2/3, max(a + w, b + v) - 2/3
                if y > x:
                    bars.append((t, u, x, y, (t + u)//2))
    for t, u, x, y, mid in bars:
        e.c.crushes.append(stroke(mid, x, mid, y, color))
    for t, x, u, y in uprights:
        start = min([t] + [m for a, b, l, r, m in bars if b == t and l-.01 <= x <= r+.01])
        end = max([u] + [m for a, b, l, r, m in bars if a == u and l-.01 <= y <= r+.01])
        e.c.crushes.append(stroke(start, x, end, y, color))

# 8-11, 20-25, 33-34, 42-44, 48-51, 78, 80, 83-86: the wide guides
# are panels of lettering. Their unjudged strokes are not extra slide
# heads. Keep the taps at the foot of each panel, holding them to the
# last trace only where there is one. Lift the original chord together
# on a wide up trace. All other taps, including the opposite hand's
# flicks alongside the narrow panels, remain independent.
for g in pjsk.longs:
    if g.kind != 'GUIDE':
        continue
    start, end = g.tick / 384, g.last / 384
    cell, width = span(*g.points[0][1:3])
    art = [l for l in pjsk.longs if l.kind != 'GUIDE' and g.tick <= l.tick < g.last]
    assert art and all(not l.head and not l.end and l.last <= g.last for l in art)
    taps = [n for n in pjsk.notes if n.tick == g.tick and not n.trace
            and cell <= n.cell + n.width/2 < cell + width]
    traces = [n for n in pjsk.notes if n.trace and g.tick < n.tick <= g.last]
    e.c.longs = [l for l in e.c.longs if not g.tick <= l.tick < g.last]
    e.clear(start, end, keys=(cell, cell + width))
    if traces:
        assert traces[-1].tick == g.last
        e.clear(end, end + 1/384, keys=(cell, cell + width))
    for n in taps:
        a, w = span(n.cell, n.width)
        if traces:
            e.hold(start, end, a, w, ex=n.crit, air='AIR' if traces[-1].flick else '')
        else:
            e.add('CHR' if n.crit else 'TAP', start, a, w)
    color = 'BLK' if traces else 'YEL'
    if start in (33.25, 34.25, 42.25, 44.25, 78.25, 80.25):
        # The small z is made of two bars and a diagonal. Draw Hz by
        # hand to keep the two letters apart on the narrow repeat.
        write(e, start + 6/384, 36/384, [
            [(0, 0), (0, 1)], [(.34, 0), (.34, 1)], [(0, .5), (.34, .5)],
            [(.57, .55), (1, .55), (.57, 0), (1, 0)]],
            cell + .8, width - 1.6, color)
    else:
        lettering(art, color)

# 21.75: four decorations cut across a single held column, which
# has no new judged head until after the hourglass. Keep the column
# continuous through the drawing without demanding extra fingers.
ink = [l for l in pjsk.longs if e.t(21.75) <= l.tick < e.t(21.875)]
assert len(ink) == 4
e.c.longs = [l for l in e.c.longs if not e.t(21.5) <= l.tick < e.t(22)]
e.hold(21.5, 22.5, 5, 6)
e.c.crushes.extend(drawing(ink))
# 23.5, 24.5, 35.875, 62.875: the tap supplies the head of its
# strip. The fork at 23.5 starts both branches on the same tap.
for m, keys in ((23.5, (5,)), (24.5, (5,)), (35.875, (0, 9)), (62.875, (8,))):
    for key in keys:
        e.cut(m, key)
        for l in e.c.longs:
            if l.tick == e.t(m) and l.points[0][1] == key:
                l.ex = True
# 28-30 and 72-74: preserve the V and W branches. The horizontal
# stroke in each A has neither a head nor a tail. Use a trail across
# the opening instead of a new slide that needs a third press.
for m in (30.0625, 74.125):
    e.drop(m, 7)
    e.draw((m, 5), (m, 11), color='YEL')
for l in e.c.longs:
    if l.tick in [e.t(m) for m in (20.5, 28.75, 29.25, 64.25, 72.75, 73.25)]:
        l.ex = True
# 44.5 and 45.75: a full-width tap and up trace coincide. 80.5
# and 81.75 repeat this on both halves, flicking outwards. Combine
# each pair so it does not leave a one-key fragment under a FLK.
for m in (44.5, 45.75):
    assert e.clear(m, m + 1/384) == 2
    e.add('TAP', m, 0, 16, air='AIR')
for m in (80.5, 81.75):
    assert e.clear(m, m + 1/384) == 4
    e.add('TAP', m, 0, 8, air='AUL')
    e.add('TAP', m, 8, 8, air='AUR')
# 44.875: the same full-width up flick repeats on two traces with
# no floor notes. Keep both beats on one AIR line. The next genuine
# tap is 0.44 s later. In the split repeat at 81 the hands swipe
# outwards on the traces. Keep those FLKs and lift on the last tap
# of the close pair, separated from the preceding one by 0.22 s.
e.line(44.875, 8, 45.375)
for m in (45.125, 45.375):
    e.cut(m, 7)
    e.plates((m, 0, 16, 5.0))
for m in (45.625, 81.625):
    for n in e.c.notes:
        if n.tick == e.t(m):
            n.air = ''

# 19: the paired slide releases lead to a single wide hit. Keep both
# hands up to that beat.
e.line(19.25, 0, 19.5)
e.line(19.25, 9, 19.5, 9)
# 31: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(31.5, 9, 31.75, 8)
# 44: sustain the central flick over the rest and land on the tap.
e.line(44.5, 0, 44.875, 0)
# 61: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(61, 8, 61.375, 8)
# 61: both hands rise on the chord. Land the right on the hold and let
# the left finish in the air.
e.line(61.5, 0, 61.6875)
e.line(61.5, 11, 61.6875, 8)
save(e, 368, 26)
