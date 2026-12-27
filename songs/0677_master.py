"""アベリア MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])


def traces(a, b):
    return [(n.tick/384, *span(n.cell, n.width)) for n in source.notes
            if e.t(a) <= n.tick <= e.t(b) and n.trace]


# m0-7: each narrow staircase walks right in 82 ms steps. The
# visible nodes are three keys apart on a strip of constant width.
# Give the two shorter answers their own start, not a jump
# back through the previous sweep.
e.clear(0, 8, ('FLK',))
for i, start_x in enumerate((0, 1, 0, 1, 2, 1, 0, 2)*2):
    m = i/2
    e.slide(*((m + j/16, start_x + 3*j, 2) for j in range(5)), ex=True)
for m in (3, 7):
    e.slide(*((m + .8125 + j/16, 4 + 3*j, 3) for j in range(3)), ex=True)

# m8 and 12: the unbroken guides have stationary pulses and
# no ups. Hold one side while the other plays the rhythm.
e.c.lines.clear()
for m, x, w in ((8, 12, 11), (12, 1, 0)):
    e.clear(m, m+3.76, keys=(w, w+5))
    e.slide((m, x, 3), *[(m+i/4, w, 5) for i in range(1, 16)], ex=m == 8)

# m24-30, 56, 64-65, 71 and 73-79: preserve the real gold
# attacks on the short holds and sweeps. The two taps at m71
# already start the headless crossing paths.
for x in (2, 13):
    e.cut(71, x)
for l in e.c.longs:
    if any(n.tick == l.tick and not n.trace and n.crit
           and span(n.cell, n.width) == l.points[0][1:3] for n in source.notes):
        l.ex = True

# m35 and 51: note heads, stems and flags are drawn in the
# middle of the two held strips. Keep m39's hatching and
# the tap on the moving strip halfway through it.
e.c.crushes[:] = [z for z in e.c.crushes if z.tick//384 not in (35, 51)]
for m, x in ((35, 6), (51, 6), (51, 10)):
    write(e, m+132/384, 1/384, [arc(0, 4, 1.25, 4, 0, 2, 10),
                                  [(1.25, 4), (1.25, 36)]], x)
write(e, 35+132/384, 1/384, [[(7.25, 35), (8.3, 28), (10.7, 21),
                               (11.1, 16), (10.4, 12)]])
for i in range(3):
    e.draw((51+(163+i)/384, 7.25), (51+(165+i)/384, 11.25), color='BLK')

# m35, 43, 51 and 59: travel out through both traces before
# the side lift, avoiding a return to the ground after 20 ms.
for m in (35.5, 43.5, 51.5, 59.5):
    e.clear(m, m+.02, ('FLK',))
    for x, right in ((5, False), (10, True)):
        l = e.long(m, x, end=True)
        l.points.extend((e.t(t), a, w, t == m+1/64)
                        for t, a, w in traces(m, m+1/64) if (a >= 8) == right)

# m46: only the inner pair has heads. Draw the two additional
# branches opening one tick later, like the first two rays.
e.c.longs[:] = [l for l in e.c.longs if l.tick != e.t(46)+1]
for g in source.longs:
    if g.tick == e.t(46)+1:
        e.c.crushes.extend(trail(g))

# m47, 55 and 63: the same outward flicks now start on taps.
# Keep both traces per hand and lift on the outermost one.
for m in (47, 55, 63):
    for x, a, b, way in ((4, 1, 0, 'L'), (10, 11, 13, 'R')):
        e.air(m, x, '')
        e.add('FLK', m+3/384, a, 4, flick=way)
        e.air(m+6/384, b, 'AU'+way)

# m79: lift right on the full accent. Start the next three
# taps with the left, then alternate into the right sweep.
# m67 and 69: the sweep slows to a stop. m80-87: a tap
# starts each narrow walk. Follow its four traces on the
# ground while leaving the other hand's taps in place. Each walk from
# the middle to the edge and back advances a key per sixteenth.
for m, x in ((67.75, 13), (69.75, 1)):
    e.drop(m+3/16, x)
    e.cut(m, 7)
    e.clear(m, m+.25, ('FLK',))
    e.slide((m, 4, 8), *traces(m, m+.25), ex=True)
for g in source.longs:
    if g.kind == 'GUIDE' and e.t(80) < g.tick < e.t(87):
        m = g.tick/384
        a = span(*g.points[0][1:3])[0]
        b = span(*g.points[-1][1:3])[0]
        e.cut(m, a)
        e.cut(m+.25, b)
        start_x = {0: 0, 5: 4, 8: 8, 13: 12}[a]
        step = 1 if b > a else -1
        e.slide(*((m + i/16, start_x + step*i, 4) for i in range(5)), ex=m >= 84)

# 32, 40 and 45: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((32.25, 11, 12), (32.5, 0, 0), (40.5, 11, 12), (45.75, 4, 4)):
    e.line(m, x, m+0.25, y)
# 38: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(38, 0, 38.25, 0)
# 38: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(38.5, 12, 38.75, 12)
# 54 and 62: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((54.5, 0), (62.5, 12)):
    e.line(m, x, m+0.25, x)
# 57: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(57, 0, 57.25, 0)
# 71: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(71.75, 0, 72)
e.line(71.75, 8, 72, 12)
save(e, 677, 31)
