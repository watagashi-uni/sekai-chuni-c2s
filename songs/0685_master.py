"""電光刹歌 MASTER"""
from song import *
from draft import path, span
e = start()
source = load_pjsk(sys.argv[1])


def steps(m, ticks, side=None):
    out = []
    for n in source.notes:
        if n.trace and e.t(m) < n.tick <= e.t(m)+ticks:
            x, w = span(n.cell, n.width)
            if side is None or (x >= 8) == side:
                out.append((n.tick, x, w, False))
    return out


def run(n, pts, air=''):
    t, x, w, _ = pts[-1]
    pts[-1] = (t, x, w, True)
    e.c.notes.remove(n)
    e.c.longs.append(Long('SLD', [(n.tick, n.cell, n.width, True)] + pts,
                          ex=n.kind == 'CHR', air=air))

# m0: an ordinary two-key tap shakes with each pulse of
# the guide. Follow the whole shape under the right taps.
e.c.lines.clear()
e.cut(0, 3)
e.cut(2, 3)
pts = [(t, x, w, v or t%96 == 0) for t, x, w, v in path(source.longs[0])]
e.c.longs.append(Long('SLD', pts))

# m3: two separate inward sweeps, ending with the middle up.
# m10: both short guides also head in. On the last pair the
# hands cross through the centre and finish on opposite sides.
e.drop(3.5, 13)
e.add('CHR', 3.5, 11, 5)
run(e.note(3.5, 13), steps(3.5, 48))
run(e.note(3.625, 1), steps(3.625, 48), 'AIR')
for n in e.c.notes:
    if n.kind == 'FLK' and e.t(10) < n.tick < e.t(10.25):
        n.flick = 'L' if n.tick < e.t(10.125) else 'R'
e.clear(10.375, 10.45)
e.drop(10.375, 1)

# 10.375: the hands meet on one wide trace, then open again.
# Use a single centre flick offset one key for same-row swipes.
for x, way, back in ((0, 'R', 'L'), (11, 'L', 'R')):
    e.add('CHR', 10.375, x, 5)
    inner = 3 if x == 0 else 8
    e.add('FLK', 10 + 25/64, inner, 5, flick=way)
    e.add('FLK', 10 + 27/64, inner, 5, flick=back)
    e.add('FLK', 10 + 28/64, x, 5, flick=back)
e.add('FLK', 10 + 26/64, 5, 5, flick='R')
# m28-34: the sideways flick is only nine milliseconds from
# either end. Mark it at the centre of the motion through the
# seven joins, instead of asking for a fresh head each time.
line = e.long(28, 0)
for m in range(28, 35):
    turn = e.note(m+65/128, 7)
    nxt = e.long(m+33/64, 12 if m%2 == 0 else 4)
    # Blend the two curves for the last and first sixteenth.
    # The midpoint stays on the original flick, centred on 8.
    bridge = []
    for dt in range(-27, 28, 3):
        t = turn.tick + dt
        u = (dt + 27)/54
        u = u*u*(3-2*u)
        x, w = line.at(t)
        y, v = nxt.at(t)
        centre = (x+w/2)*(1-u) + (y+v/2)*u
        width = w*(1-u) + v*u
        width += (6-width)*4*u*(1-u)
        bridge.append((t, centre-width/2, width, dt == 0))
    line.points = ([q for q in line.points if q[0] < bridge[0][0]] + bridge
                   + [q for q in nxt.points if q[0] > bridge[-1][0]])
    line.air = nxt.air
    e.c.notes.remove(turn)
    e.c.longs.remove(nxt)


# m48-49, 56-57 and 62-63: the inward traces link an outer
# tap to the hold. Start there, keeping the tap or genuine
# outward flick played by the other hand on every change.
def enter(m, key, target, dt):
    n = e.note(m, key)
    l = e.long(m+dt/384, target)
    pts = steps(m, dt)
    if 62 < m < 64:
        pts = [pt for pt in pts if (pt[1] >= 8) == (key > 8)]
    e.cut(m, key)
    e.clear(m+4/384, m+dt/384, ('FLK',))
    l.kind, l.ex = 'SLD', n.kind == 'CHR'
    l.points[:0] = [(n.tick, n.cell, n.width, True)] + pts


enter(48.75, 13, 7, 9)
enter(56.75, 1, 7, 9)
enter(49.875, 1, 6, 12)
enter(57.875, 13, 9, 12)
for i in range(5):
    enter(62.375+3*i/8, 13 if i%2 == 0 else 1, 7, 12)

# m64-65: the free hand travels across the central hold.
# Keep its four trace positions, with the lift on the far end.
for i in range(4):
    m = 64.375+3*i/8
    e.clear(m, m+.08, ('FLK',))
    way = 'L' if i%2 else 'R'
    for t, x, w, _ in steps(m, 24):
        e.add('FLK', t/384, x, w, flick=way, air='AU' + way if t == e.t(m) + 24 else '')

# m70-71 and 74-75: squeeze to the edge, then open out from
# a centre chord. Keep the opposite squeeze when the four
# widening strips begin. Their fourth path starts one tick
# late without a new attack. Align it with the other three.
for m, key in ((70, 12), (74, 1)):
    run(e.note(m, key), steps(m, 9))
    e.clear(m+.5, m+.53)
    for right in (False, True):
        x = 8 if right else 4
        e.add('CHR', m+.5, x, 4)
        run(e.note(m+.5, x), steps(m+.5, 9, right))
    run(e.note(m+.875, 1 if m == 70 else 13), steps(m+.875, 9))
    for l in e.c.longs:
        if l.tick in (e.t(m+.875), e.t(m+.875)+1):
            t, x, w, _ = l.points[0]
            l.points[0] = (e.t(m+.875), x, w, True)
            l.ex = True
    # The releases travel another one, two or three traces.
    # Lift only after the hand has reached the last one.
    for i in range(1, 4):
        a = m+1.125+i/4
        l = next(l for l in e.c.longs if l.last == e.t(a))
        pts = steps(a, 3*i)
        e.clear(a, a+.03)
        t, x, w, _ = pts[-1]
        l.points.extend(pts[:-1]+[(t, x, w, True)])

# m77-80: the wider gold tap is the attack of each headless
# short hold. Keep the separate releases and the other taps.
for g in source.longs:
    if e.t(77) < g.tick < e.t(81) and not g.head:
        x = span(*g.points[0][1:3])[0]
        e.cut(g.tick/384, x)
        e.long(g.tick/384, x).ex = True

# m83: finish the rapid alternating taps with the left lift
# and the centre up. Four evenly spaced ups stay in the air
# until the side traces require alternating hands at m84.875.
e.kind(83.875, 7, 'CHR')
e.clear(84, 84.75)
e.line(83.875, 7, 84.625)
e.plates(*[(84.125+i/4, 7, 2, 5) for i in range(3)])

# m104-105: each tap leads four traces, only 9 ms apart. Each
# stroke runs straight across, including the first step inside the tap.
# m109: the same short gesture turns back out of the slide.
for i in range(8):
    m = 104.25+(i//2)*.375+(i%2)*.125
    e.clear(m, m+.04, ('FLK',))
    for t, x, w, _ in steps(m, 12):
        e.add('FLK', t/384, x, w, flick='L' if i%2 else 'R')
e.clear(109.375, 109.41, ('FLK',))
l = e.long(109, 13)
pts = steps(109.375, 9)
l.points.extend(pts[:-1]+[(pts[-1][0], 8, 8, True)])

# 18: hold both slide releases up to the next chord.
e.line(18.375, 0, 18.75, 0)
e.line(18.375, 11, 18.75, 11)
# 26: hold both slide releases up to the next chord.
e.line(26.375, 0, 26.75, 0)
e.line(26.375, 9, 26.75, 11)
# 35, 51 and 59: keep both hands up from the lifts to the next pair of
# hits.
for m, x, y in ((35.5, 0, 0), (35.5, 9, 11), (51.625, 0, 0), (51.625, 11, 12), (59.625, 0, 0),
                (59.625, 11, 11)):
    e.line(m, x, m+0.25, y)
# 52 and 60: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((52.625, 12), (60.625, 0)):
    e.line(m, x, m+0.25, x)
# 77, 78 and 79: alternate the hold releases, starting on the right.
# Leave the long notes to the opposite hand.
for m, x, y in ((77.75, 12, 11), (78.75, 0, 0), (79.75, 12, 9)):
    e.line(m, x, m+0.25, y)
# 96: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(96.75, 11, 97, 11)
save(e, 685, 31)
