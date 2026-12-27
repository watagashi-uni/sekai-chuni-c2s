"""エンパープル APPEND"""
from song import *
e = start()
pjsk = load_pjsk(sys.argv[1])
# 3-3.5: the slide whose edges shake every few ticks: an effect, kept as PJSK draws it.
# 25.5-25.875, 52.5-52.917: critical traces a lane (or two) apart every 1/24 (0.074 s) along a guide, from
# a trace that is not flicked: 25.5 left to right across the field as the other hand lets go of the two
# slides it carried there; 52.5 right to left and back in a V, over the other hand's hold. The draft makes
# AIR lines of them and drops the traces, but nothing is flicked to lift from: the hand stays down and goes
# with them (0623 87, 0128 65.75), a narrow SLIDE with a node on each, its head an ExTAP (a trace).
for a, b in ((25.5, 25.875), (52.5, 52.917)):
    e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(a)]
    e.cut(a, 0 if a == 25.5 else 13); e.cut(b, 13)
    run = sorted((n for n in pjsk.notes if n.trace and e.t(a) <= n.tick <= e.t(b) + 1), key=lambda n: n.tick)
    # Nine intervals cross twelve keys. Put the faster steps together,
    # retaining the gap before the V and the sharp turn at its tip.
    cells = (0, 1, 2, 3, 5, 7, 9, 10, 11, 12) if a == 25.5 else (12, 9, 6, 2, 0, 2, 4, 6, 9, 12)
    e.glide(4, *((n.tick/384, x) for n, x in zip(run, cells, strict=True)), ex=True)
# 33.5625-33.8125: three critical slides, each ending (unjudged) on a critical trace of its own keys: that
# trace is its end, not a second touch on it.
for m, key in ((33.5625, 1), (33.6875, 13), (33.8125, 1)): e.cut(m, key)
# 34.5, 60.5: the six traces cross the tip of the narrowing strip.
# It stays under the first hand while the free hand swipes past it.
e.swipe(34.5 - 9/384, 4, 'R')
e.swipe(60.5 - 9/384, 12, 'L')
# 38.53: two traces swipe right 0.028 s apart into the head of the hold on 13-16, 0.028 s after the last:
# the head is touched early: ExTAP.
e.long(38.5625, 14).ex = True
# 59.4375-59.8125: a tap with a guide running beside each slide to the same place, by turns left and right:
# both are written as slides into one, the hand pressing both and carried over (draft).
# 60.875: three slides that meet and go on as one (PJSK's own, the two outer ones the same from there on).

# 26.75: the two ups land on the first two keys of the triple.
e.line(26.75, 0, 27, 0)
e.line(26.75, 5, 27, 7)
# 27.75 and 28.75: both right fingers rise as the left starts
# its arc. Only the outside finger returns on the second landing.
for m in (27.75, 28.75):
    e.line(m, 8, m+.25, 8 if m < 28 else None)
    e.line(m, 12, m+.25, 12)
save(e, 507, 30)
