"""IMAWANOKIWA APPEND"""
from song import *
e = start()
T = e.t

# 6, 94.56-94.63: the lane boundaries now meet the adjacent slide exactly.
# Keep the four-key critical note at 94.56 to match the original span.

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
# across the gap, a key over each hold (draft has it 5-11, two keys over each), an ExTAP as
# it is struck on held keys. The hands cannot lift: the flicks up at the edges are ExTAPs without AIR.
for m in (34.25, 68.25):
    for n in e.c.notes:
        if T(m) <= n.tick < T(m + 1.75):
            if (n.cell, n.width) == (5, 6): n.cell, n.width, n.kind = 6, 4, "CHR"
            elif n.air: n.air, n.kind = '', 'CHR'

# 37.25, 71.25: draft turned the critical node in the middle of the two slides that swerve out (a
# point where both join, 8 keys wide for one tick) into a spike two ticks long: taken out.
for m in (37, 71):
    for l in e.c.longs:
        if l.tick == T(m): l.points = [q for q in l.points if not (q[3] and T(m + .25) < q[0] < T(m + .26))]
# 71.25-71.5 (two slides at the edges that leap from side to side every 6 ticks) and 56-59.75 (holds whose
# width flickers every 3 ticks): effects, kept as PJSK draws them.

# 81.69-81.88: one sweep to the left over critical traces 1/32 apart (all FLK): all flick to the left.
for n in e.c.notes:
    if n.kind == 'FLK' and T(81.7) <= n.tick <= T(81.88): n.flick = 'L'

# 41.5: lift the outside pair while the gold key sends
# the opposite hand out on two traces. Then mirror it.
e.flick(41.5+1/64, 3, 'L')
e.flick(41.75+1/64, 11, 'R')

# 8: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(8.875, 9, 9.125, 11)
# 36: keep the right hand up from the flick to the next hold while the
# left follows the long note.
e.line(36.5, 11, 36.6875, 8)
save(e, 584, 35)
