"""snooze MASTER"""
from song import *
from draft import span, trail
e = start()
source = load_pjsk(sys.argv[1])

def sweep(m, last, x, *, ex=True, air=''):
    a = e.t(m)
    n = e.note(m, x)
    e.cut(m, x)
    e.clear(m+1/384, (a+last+1)/384, ('FLK',))
    pts = [(q.tick/384, *span(q.cell, q.width), q.tick == a+last)
           for q in source.notes if a < q.tick <= a+last and q.trace]
    e.slide((m, n.cell, n.width), *pts, ex=ex, air=air)

# m14: the two-cell critical trace is a step in the swipe.
# Carry the gold hit outward in 100 ms, keeping the new middle
# taps. m15: both traces of each answer lead inwards.
for m in (14, 14.1875, 14.5):
    e.cut(m + 1/48, 3 if m == 14.1875 else 11)
    sweep(m, 24, 7)
for m in (15, 15.25, 15.625):
    for n in e.c.notes:
        if e.t(m) < n.tick <= e.t(m)+24 and n.kind == 'FLK':
            n.flick = 'R' if m == 15.25 else 'L'

# m21: one gold hit starts the swelling slide, with the short
# unjudged branch drawn beside it. m23: one full tap starts
# both halves of the opening and both lift together.
e.cut(21, 5)
e.c.longs = [l for l in e.c.longs if not (l.tick == e.t(21) and l.last == e.t(21.0625))]
e.long(21, 5).ex = True
e.c.crushes.extend(trail(next(l for l in source.longs if l.tick == e.t(21) and not l.end)))
e.cut(23, 8)
for l in e.c.longs:
    if l.tick == e.t(23) and l.points[-1][1] == 0:
        l.ex = True

# m30.75: two taps lead across and back in 32nds, sharing a
# single centre trace at each crossing. Neither hand lifts.
# Protect the independent double head reached 50 ms later at m31.
e.c.lines.clear()
e.clear(30.75, 31)
for gold, x in ((True, 0), (False, 11)):
    pts = [(30.75, x, 5)]
    for step in range(1, 8):
        t = e.t(30.75) + step*12
        row = [n for n in source.notes if n.tick == t]
        n = row[0] if len(row) == 1 else next(q for q in row if q.crit == gold)
        pts.append((t/384, *span(n.cell, n.width), step == 7))
    e.slide(*pts, ex=gold)
for x in (0, 11):
    e.long(31, x).ex = True

# m35: the four traces leave each gold centre tap in 67 ms,
# while the other hand takes an independent up on the edge.
for m in (35, 35.5, 35.6875, 35.875):
    sweep(m, 16, 7)

# m36.6875 is a real tap on the moving strip. m37: stay down
# on the inward guide to the central hold. The other hand takes
# the zigzag of gold traces over it, then lifts on the right
# together with the hold release. Both final guides coincide.
sweep(37, 72, 12, ex=False)
e.long(37.25, 7).ex = True
e.clear(37.25, 37.51)
pts = [(n.tick/384, *span(n.cell, n.width), n.tick in (e.t(37.25), e.t(37.5)))
       for n in source.notes if e.t(37.25) <= n.tick <= e.t(37.5)]
pts.insert(-1, (37 + 27/64, 11, 5, False))
e.slide(*pts, ex=True, air='AIR')

# m37.875 and 41.5: the slide or hold is reached straight from
# a fast sweep. Include the traces before its original head.
for m, d, key in ((37.875, 16, 2), (41.5, 18, 11)):
    a = e.t(m)
    l = e.long((a+d)/384, key)
    points = [(n.tick, *span(n.cell, n.width), n.tick == a)
              for n in source.notes if a <= n.tick < a+d and not n.flick]
    e.clear(m, (a+d)/384, ('FLK',))
    if m == 37.875:
        e.cut(m, 6)
    l.points[:0] = points
    l.kind, l.ex = 'SLD', True

# m41: both short strokes run towards the centre. m45: follow
# the overlapping traces outwards under the separate up.
e.note(41 + 1/64, 9).flick = 'L'
e.note(41 + 13/64, 4).flick = 'R'
sweep(45.625, 48, 9, ex=False)

# m50: both leftward sweeps have critical starts.
e.long(50.5, 6).ex = True
e.long(50.75, 12).ex = True
save(e, 554, 31)
