"""キュートなカノジョ MASTER"""
from song import *

e = start()
# m26: the outside taps lead three groups of inward swipes.
# m40/44: sweep to the inner trace and immediately turn back.
# Follow the direction of travel even when passing the middle.
for m, step, way in ((26, 1/32, 'LLL'), (26.25, 1/32, 'RRR'),
                     (26.5, 1/32, 'LLL'), (40.75, 1/24, 'LLLRRR'),
                     (44.75, 1/24, 'RRRLLL')):
    for i, direction in enumerate(way, 1):
        n, = (n for n in e.c.notes if n.kind == 'FLK' and n.tick == e.t(m + i*step))
        n.flick = direction

# A broad hand reversing at the centre of the old four-key
# tip could stop short of a flick. Aim at the far two keys
# of that trace on both sides, keeping all six swipe beats.
e.place(40.875, 6, 5, 2)
e.place(44.875, 9, 9, 2)

# m41/45: the inner tip and the return share a lane. Wait
# there for the second outside tap, then follow the step back.
for m, x in ((41, 8), (45, 6)):
    out = e.long(m + 1/4, x, end=True)
    back = e.long(m + 3/8, x)
    assert out.points[-1][1:3] == back.points[0][1:3]
    t, cell, w, _ = out.points[-1]
    out.points[-1] = (t, cell, w, False)
    out.points.extend(back.points)
    e.c.longs.remove(back)

# m53/57: the hand free of the curve lifts in the middle,
# then the sliding hand takes the second up as the first
# returns outside. m69/73/81: alternate the full-width flicks.
for m in (53, 57):
    e.air(m + 5/8, 8, 'AIR')
for m, way in ((69, 'AUR'), (73, 'AUL'), (81, 'AUR')):
    e.air(m + 5/8, 8, way)
save(e, 391, 30)
