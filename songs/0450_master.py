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

save(e, 450, 30)
