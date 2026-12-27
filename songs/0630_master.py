"""幸福刑 MASTER"""
from song import *
e = start()
# m39.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m26: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(26, 0, 26.25, 1)
e.line(26, 11, 26.25, 8)
e.line(28, 0, 28.25, 5)
e.line(28, 11, 28.25)
e.kind(44.75, 3, 'CHR')
e.line(44.75, 3, 45)
e.kind(45.75, 8, 'CHR')
e.line(45.75, 8, 46, 11)

# m20: keep the short zigzag under the same hand while
# the right strikes the separate tap on the last pulse.
e.follow(20.5, 0)

# m4.16667: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(4 + 64/384, 12, 'CHR')
e.kind(8 + 64/384, 11, 'CHR')

# 9, 11, 13 and 15: the wide tap shrinks through two traces
# into a trace-headed curve. Give each real hit its own head.
# At the handovers, meet edge to edge and open up within two
# ticks. At 13 both halves share the full-width unjudged tip.
for m, x, w in ((9, 0, 16), (11, 0, 12), (13, 8, 8), (15, 4, 12)):
    if m == 13:
        prev = e.long(m, 8, end=True)
        prev.points[-1:] = [(e.t(m)-2, *prev.at(e.t(m)-2), False), (e.t(m), 0, 8, True)]
    arm = e.long(m+3/64, 8)
    e.cut(m, 0)
    e.clear(m, m+3/64, ('FLK',))
    pickup = [(e.t(m), x, w, True)]
    if m != 9:
        pickup.append((e.t(m)+2, 0, 16, False))
    arm.points[:0] = pickup
    arm.ex = m != 9
# 9-15: follow the three-dot brushes from their first trace.
# 32 and 49: the trace in the fork goes towards the new strip.
for m in (9, 10, 11, 13, 14, 15):
    n = e.note(m+.625, 6 if m in (9, 11, 14) else 9, ('FLK',))
    n.flick = 'R' if m in (9, 11, 14) else 'L'
for m in (32, 49):
    e.note(m+.25+3/384, 9, ('FLK',)).flick = 'L'
    e.note(m+.75+3/384, 5, ('FLK',)).flick = 'R'

# 21 and 33: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m in (21, 33.5):
    e.line(m, 0, m+0.375, 4)
# 22: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(22.75, 9, 23, 8)
# 50: carry the left flick inwards to the next slide.
e.line(50.5, 0, 50.75, 5)
# 57 and 61: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((57, 0, 5), (61, 11, 8)):
    e.line(m, x, m+0.1875, y)
# 60: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(60.75, 3, 60.9375, 5)

# 10 and 14: change hands beside each quarter-width tip,
# leaving the free fingers to sweep the next three traces.
e.handoff(10, 4, 12)
e.handoff(14, 0, 12)

# 24, 36 and 53: sweep in from the edge at each real strike. Leave
# the opposite holds, slide and outward flick in place.
for m, x, y in ((24, 0, 3), (36.25, 11, 8), (36.75, 0, 3), (53.25, 11, 8), (53.75, 0, 3)):
    e.lead_in(m, x, 6, y)
save(e, 630, 28)
