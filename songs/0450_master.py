"""オペラ！スペースオペラ！ MASTER"""
from song import *
from draft import path

e = start()

# m2: follow the long diagonal from the actual tap. The final
# critical trace carries an up flick on the right.
e.long(2.75, 0).air = 'AIR'

# m29-31: three drawn waves start with ordinary taps. Follow each
# curve on the keys with the original four trace times, while the
# other hand taps on every beat.
e.c.lines.clear()
for g in e.source.longs:
    if g.kind == 'GUIDE' and 29 <= g.tick/384 < 32:
        x = round(g.points[0][1])
        e.cut(g.tick/384, x)
        e.cut(g.last/384, x)
        nodes = [(t, a, w, True) for t, a, w, _ in g.points]
        e.c.longs.append(Long('SLD', path(Long('SLD', nodes, ease=g.ease))))

# m50/86: one hand lifts and waits for the centre, the other
# swings in on a short arc. Let the airborne hand stay up.
for m, x in ((50, 0), (86, 11)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m + .375)

# m52/88: lift only the outer hand. The middle flick and four
# traces take 76 ms together, one outward brush from the gold key.
for m, directions in ((52, 'LRL'), (88, 'RLR')):
    for i, way in enumerate(directions):
        t = m + i/4
        e.air(t, 8, '')
        e.swipe(t + 1/64, 4 if way == 'L' else 8, way)

# 3: carry the right slide release inwards to the next tap.
e.line(3, 11, 3.25, 8)
# 14, 18 and 98: hold both flicks through the rest. Only the side with
# a new hit needs to land.
for m, x, y in ((14.375, 0, 0), (14.375, 11, None), (18.375, 0, None), (18.375, 11, 11),
                (98.75, 0, None), (98.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 16, 20 and 45: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((16, 11, 11), (16.5, 0, 5), (20, 0, 0), (20.5, 11, 11), (45, 8, 8)):
    e.line(m, x, m+0.25, y)
# 64-68: sustain the flicks over the offbeats on the other side. Land
# on the next tap for that hand.
for m, x in ((64.75, 0), (65.25, 12), (66.25, 12), (67.25, 0), (67.75, 0), (68.25, 0), (68.75, 0)):
    e.line(m, x, m+0.25, x)
# 91 and 94: sustain the flicks over the offbeats on the other side.
# Land on the next tap for that hand.
for m, x in ((91.25, 12), (91.75, 12), (94.25, 0)):
    e.line(m, x, m+0.25, x)
save(e, 450, 30)
