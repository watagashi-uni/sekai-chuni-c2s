"""虚ろを扇ぐ APPEND"""
from song import *
from draft import trail
e = start()
pjsk = load_pjsk(sys.argv[1])
# 1-3.75: all nine traces stay on the same central pair of keys.
# Keep the gold pulses. Only the drawing branches and winds all
# the way across. The first actual flicks go outwards at 3.875.
e.c.lines = [l for l in e.c.lines if l.points[0][0] >= e.t(3.875)]
for g in pjsk.longs:
    if g.kind == 'GUIDE' and e.t(1) <= g.tick < e.t(3.75) and len(g.points) > 2:
        e.c.crushes.extend(trail(g))
# 28.9375-29.125: the right hand's tap and five critical traces 1/32 (0.0605 s, just past a sweep) apart
# creeping left and one step back: FLKs (draft), the arrows the way the hand goes; it runs on into the
# critical slide at 5-11 0.06 s after the last, whose head is an ExTAP.
for m, key, way in ((28.9688, 10, 'L'), (29.0, 8, 'L'), (29.0938, 5, 'R')): e.note(m, key).flick = way
e.long(29.125, 8).ex = True
# 29.25, 64.375: the right hand's slide ends flicked up and the left hand's ends 1/8 later in the middle
# (5-11): the draft takes that for the right hand and drops the first AIR as too close. Back on: the right
# hand's next AIR is 0.48 s on. (29.375's stays off: the left hand flicks again 0.24 s later at 29.5.)
for m in (29.25, 64.375): e.long(m, 13, end=True).air = 'AIR'
# 74.625: the right hand flicks right off 8-13, the left flicks 4-12 left 1/8 later: two hands, so the AIR
# the draft dropped (taking 4-12, the middle, for the right hand) goes back on.
e.air(74.625, 10, 'AUR')
# 31.125-31.75: keep the stops on the wide strips. Both hands
# stay down on the outside four keys after the last stop.
# Use the real edge ups for the two releases.
for x in (0, 12):
    arm = e.carry(31.5, x, (31.75, x, 4), air='AIR')
    arm.points.insert(-1, (e.t(31.5)+2, x, 4, False))
edges = [z for z in e.c.crushes if z.tick == e.t(31.5) and z.duration == 96 and not z.interval]
assert len(edges) == 4
for z in edges: e.c.crushes.remove(z)
# 45.625-49.875: a tap flicked aside and a trace 1/96 later just past it that way: AIR and the trace as FLK
# or (critical) CHR (draft; hands.py's tight leaps are this swipe).
# 60.25: the scroll leaps and slows while guides fly out from the middle: drawn as trails (draft).
# 67.5-67.75: after the leap at 67.5 PJSK fills the full-width hold with four critical guides narrowing to
# points, the ribs of a fan (the draft leaves guides along a long note undrawn): their edges in black trails
# on the hold, nothing to strike.
for g in [l for l in pjsk.longs if l.kind == 'GUIDE' and e.t(67.5) <= l.tick < e.t(67.51)]:
    (t0, a, w, _), (t1, b, v, _) = g.points[0], g.points[1]
    e.draw((t0 / 384, a), (t1 / 384, b), color='BLK')
    e.draw((t0 / 384, a + w), (t1 / 384, b + v), color='BLK')
# 78-78.875: the left hand rests on a guide at 0-4 with a trace on it each beat beside its taps at 5-8:
# FLK and TAP together (draft).

# 28 and 64: carry the centre slide releases across the gaps to the
# next taps.
for m, x, y in ((28.5, 5, 8), (64.5, 5, 4)):
    e.line(m, x, m+0.25, y)
# 32, 33 and 34: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((32.875, 12), (33.375, 12), (34.875, 0)):
    e.line(m, x, m+0.25, x)
# 36 and 37: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((36.875, 0), (37.125, 11)):
    e.line(m, x, m+0.25, x)

# 29.125: the turning stroke brushes the left head 61 ms before
# it starts. Protect that attack beside the gold trace head.
e.long(29.125, 0).ex = True

# 30.875: one gold hit spans both silent halves. Strike
# the two heads together and keep both paths through the stops.
e.cut(30.875, 7)
for x in (0, 8): e.long(30.875, x).ex = True
save(e, 280, 30)
