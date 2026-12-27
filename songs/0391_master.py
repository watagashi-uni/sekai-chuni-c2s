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

# m41/45: keep the two distinct arcs. There is an eighth
# rest on the inside while the outside hand repeats its tap.

# m53/57: the hand free of the curve lifts in the middle,
# then the sliding hand takes the second up as the first
# returns outside. m69/73/81: alternate the full-width flicks.
for m in (53, 57):
    e.air(m + 5/8, 8, 'AIR')
for m, way in ((69, 'AUR'), (73, 'AUL'), (81, 'AUR')):
    e.air(m + 5/8, 8, way)

# 5 and 6: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((5.5, 0, 0), (6.5, 11, 12)):
    e.line(m, x, m+0.25, y)
# 7, 62 and 63: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((7.875, 0), (62, 0), (63, 11)):
    e.line(m, x, m+0.25, x)
# 19, 47, 78 and 82: hold both flicks up to the next chord.
for m, x, y in ((19, 0, 0), (19, 8, 11), (47, 0, 0), (47, 8, 11), (78, 0, 5), (78, 8, 11), (82, 0, 0),
                (82, 8, 7)):
    e.line(m, x, m+0.25, y)
# 50 and 54: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((50.75, 12), (54.75, 0)):
    e.line(m, x, m+0.25, x)
save(e, 391, 30)
