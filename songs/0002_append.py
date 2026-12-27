"""ロキ APPEND"""
from song import *
e = start()
def lift(m, keys, n):
    """AIR on the ends of the n long notes that end within 2 ticks of m over keys (a, b)."""
    ends = [l for l in e.c.longs if abs(l.last - e.t(m)) <= 2 and l.points[-1][1] < keys[1] and keys[0] < l.points[-1][1] + l.points[-1][2]]
    assert len(ends) == n, (m, len(ends))
    for l in ends: l.air = 'AIR'
# 1.5: the slide that ran right to 11-16 sweeps back left over three traces 1/64 apart into the HOLD at
# 0-5. The draft's flicks point by the side of the field (R R L); the hand moves left: all L. The
# swipe's last trace (3-8) covers the HOLD's keys 0.025 s before its head: ExTAP.
for m, key in ((1.5156, 9), (1.5312, 7)): e.note(m, key).flick = 'L'
e.long(1.5625, 2).ex = True
# 11.75-11.875: each hand's slide runs out to the edge and an unjudged one runs from the same head in to
# the middle (an X), where a trace flicks up as the outer ones flick up. The inner ones are held like
# the outer (one palm a side, 9 keys); the trace on their ends is the lift, not a rub: AIR on those
# ends instead of the FLK, all four lifting together.
e.cut(11.875, 7)
lift(11.8724, (5, 11), 2)
# 18.75, 19: a tap at 0-5 swept right over two traces: the draft's first FLK points left; R.
for m in (18.7656, 19.0156): e.note(m, 4).flick = 'R'
# 19.125-21.75: a tap swept 1/64 on over one trace into a HOLD 1/64 later; the trace covers the HOLD's
# keys 0.025 s before its head (guard() lets it be): ExTAP heads.
for m, key in ((19.1562, 13), (20.2812, 2), (20.7812, 13), (21.2812, 2), (21.7812, 13)): e.long(m, key).ex = True
# 13.75-13.875, 24.875-25: two flicks up by the same hand 0.2 s apart: only the second keeps its AIR (draft).
# 28.25-34: one hand holds the middle slide for six bars while the other plays the holds and slides
# around it, two of them (29.25, 31.25) on the middle slide's own keys: PJSK's design (check.py's notes
# on a long note and "HOLD repeats a stationary part").
# 37.75-38.125: a tap swept left over traces 1/128 apart; at 12-16 the draft's first FLK points right: L.
for m in (37.8906, 38.1406): e.note(m, 10).flick = 'L'
# 39.25, 39.75: three slides fanned 1/64 apart by one hand, sliding across together; the second one
# moves over the third's keys just before its head: ExTAP (the second already is). They end under a
# trace flicked up over all three: that is their lift, AIR on the three ends, not a FLK on them.
for m, key in ((39.2812, 8), (39.7812, 6)): e.long(m, key).ex = True
e.cut(39.5, 4)
lift(39.4987, (0, 9), 3)
e.cut(40, 12)
lift(39.9987, (7, 16), 3)
# 44.25, 44.5: a critical tap swept right over three traces 1/64 apart: TAP and three FLKs, kept (one swipe).
# 54.25-54.75: both hands hold a slide at the edge while PJSK flicks up on it every 1/32 (a wiggle of the
# holding finger): FLKs rubbed on the held slides, lifted at their ends (draft); the slides stay held.

# 30 and 32: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((30, 11), (32, 0)):
    e.line(m, x, m+0.25, x)
save(e, 2, 29)
