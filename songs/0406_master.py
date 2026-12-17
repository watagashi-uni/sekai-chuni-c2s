"""ARQETYPE MASTER"""
from song import *
from draft import span
e = start()
source = load_pjsk(sys.argv[1])

# m6-10, 87-89 and 93-95. The short swipes run inward.
# Follow the guide direction for each step, including the
# last six triplets whose gold heads grow to full width.
for g in source.longs:
    if g.kind == 'GUIDE' and (g.tick < e.t(11) or g.tick >= e.t(87)):
        for n in e.c.notes:
            if g.tick < n.tick <= g.last and n.kind == 'FLK':
                n.flick = 'R' if g.points[0][1] < g.points[-1][1] else 'L'

def follow(m, k, end, air=''):
    a = e.note(m, k)
    e.c.notes.remove(a)
    steps = [(n.tick/384, *span(n.cell, n.width), False) for n in source.notes
             if e.t(m) < n.tick <= e.t(end) and n.trace]
    e.clear(m, end+.005, ('FLK',))
    e.slide((m, a.cell, a.width), *steps[:-1], steps[-1][:3], ex=a.kind == 'CHR', air=air)

# m44.75. Left sweeps in and back out in one gesture.
# Lift on the final left trace with the real right flick.
follow(44.75, 2, 45, 'AUL')

# m56. Each right-hand hit runs through three traces 31 ms
# apart. Flick left past the end of each guide, keeping the
# separate gold hits and the widening last step.
for n in e.c.notes:
    if e.t(56.25) < n.tick < e.t(56.875) and n.kind == 'FLK': n.flick = 'L'

# m78-81. No flick starts these four out-and-back guides.
# Stay on the ground for all four traces and keep the gold
# hits at the other side on both ends of every curve.
e.c.lines.clear()
for m, k in ((78.5, 13), (79.5, 7), (80.5, 2), (81.5, 7)):
    e.kind(m, k, 'TAP')
    e.cut(m+.25, k)
    follow(m, k, m+.25)

# m83 and 85. The short diagonals and the returning curves
# already pass through each trace. Keep the opposite attacks.
save(e, 406, 31)
