"""虚ろを扇ぐ APPEND"""
from song import *
e = start()
pjsk = load_pjsk(sys.argv[1])
# 1-3.75: lone traces in the middle, each with a guide to the next (two that open into a lens, one that
# waves from edge to edge): CHRs and AIR lines along the guides (draft). 3.875: the critical traces flicked
# outwards, then PJSK leaps 10000x: FLKs; the guides inside the leap are not seen.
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
# 31.125-31.75: PJSK's stop-and-go scroll over the wide slides; the guides held at the edges after them are
# drawn (draft) and the traces flicked up at their ends are FLKs.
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
save(e, 280, 30)
