"""IMAWANOKIWA APPEND"""
from song import *
e = start()
T = e.t


def straight(l):
    """A long note held still on the keys of its head, up to its end."""
    l.kind, l.points = 'HLD', [l.points[0], (l.last, *l.points[0][1:3], True)]


# 6, 94.56-94.63: keys side by side in PJSK that rounding laid one key over the end of the long note
# beside them: narrowed by that key.
e.place(6, 4, 3, 2)
e.place(94.5625, 11, 10, 3); e.place(94.625, 8, 7, 2)

# 7.5, 30.5: one tap and two slides on the same keys under it, which part to either side (and at 30.5
# come back): the tap is their heads, a half each, so that two heads are not on top of each other.
# At 30.5 both also end on the same keys; there too a half each. The tap at 30.5 is critical.
for m, ex in ((7.5, False), (30.5, True)):
    e.cut(m, 8)
    two = sorted((l for l in e.c.longs if l.tick == T(m)), key=lambda l: l.points[len(l.points) // 2][1])
    assert len(two) == 2, m
    for l, (cell, w) in zip(two, ((6, 2), (8, 3))):
        l.points[0] = (T(m), cell, w, True); l.ex = ex
        if l.points[-1][1:3] == (6, 5): l.points[-1] = (l.last, cell, w, True)

# 23.75, 52.125-55.875, 75.5, 75.75: a critical tap on top of the head of a hold: the hold's head, an ExTAP.
# 52.25-56: the critical trace on each end of those holds is the end itself, not a key to strike again.
for l in e.c.longs:
    t, cell, w = l.points[0][:3]
    for n in [n for n in e.c.notes if n.kind == 'CHR' and n.tick == t and (n.cell, n.width) == (cell, w) and not n.air]:
        e.c.notes.remove(n); l.ex = True
    t, cell, w = l.points[-1][:3]
    for n in [n for n in e.c.notes if n.kind == 'CHR' and n.tick == l.last and (n.cell, n.width) == (cell, w) and not n.air]:
        e.c.notes.remove(n)

# 30, 38, 64, 72: the flicks up off the two critical taps / slide ends are drawn out by a guide to a critical
# trace flick 4 ticks later, further out. The AIR is that motion; a FLK there would be rubbed while lifting.
for m in (30.0104, 38.0104, 64.0104, 72.0104):
    for key in (2, 13): e.cut(m, key)

# 34.25-36, 68.25-70: two narrow slides held still in the middle (4-7, 9-12), the critical melody between
# them and beats at the edges: charting.md 7, "one hand per hold" (this very passage is the example there).
# A hand holds each, its thumb takes the middle and its outer fingers the beats. The middle key lies
# across the gap, a key over each hold (draft had it 7-11, two keys over the right one only), an ExTAP as
# it is struck on held keys. The hands cannot lift: the flicks up at the edges are ExTAPs without AIR.
for m in (34.25, 68.25):
    for n in e.c.notes:
        if T(m) <= n.tick < T(m + 1.75):
            if (n.cell, n.width) == (7, 4): n.cell, n.width, n.kind = 6, 4, 'CHR'
            elif n.air: n.air, n.kind = '', 'CHR'

# 37.25, 71.25: draft turned the critical node in the middle of the two slides that swerve out (a
# point where both join, 8 keys wide for one tick) into a spike two ticks long: taken out.
for m in (37, 71):
    for l in e.c.longs:
        if l.tick == T(m): l.points = [q for q in l.points if not (q[3] and T(m + .25) < q[0] < T(m + .26))]
# 71.25-71.5: two slides at the edges that leap from side to side every 6 ticks (at 37.25 the same two sweep
# in and out smoothly): an effect. Under two flat hands; held at the edges, each up to its flick.
for key in (1, 13): straight(e.long(71.25, key))

# 56-59.75: holds whose width flickers between 4 lanes and 1 every 3 ticks (an effect): held still.
for l in e.c.longs:
    if T(56) <= l.tick <= T(58) and len(l.points) > 10: straight(l)

# 81.69-81.88: one sweep to the left over critical traces 1/32 apart (all FLK): all flick to the left.
for n in e.c.notes:
    if n.kind == 'FLK' and T(81.7) <= n.tick <= T(81.88): n.flick = 'L'
save(e, 584, 35)
