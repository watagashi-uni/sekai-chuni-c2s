"""ロスタイムメモリー MASTER"""
from song import *
from draft import trail

e = start()

# m4: the right tail and the two UP traces repeat on the same keys.
# Keep the hand up for both beats. The keys at 4.625 need a clear view.
e.clear(4.25, 4.625, ('FLK',))
e.line(4, 13, 4.5, via=[(4.25, 12, 3, 5, True)])

# m21/25/30/34/38/43/71/85/94: the critical taps supply the
# unjudged heads, including both sides of the shaking pair at m85.
# Keep the original paths and give each tap a single gold head.
for m, x in [(21.25, 4), (25.25, 4), (30.875, 8), (34.875, 3),
             (38.875, 8), (43.875, 1), (43.875, 9), (71.375, 7),
             (85.875, 0), (85.875, 9), (94.25, 11)]:
    e.cut(m, x)
    e.long(m, x).ex = True

# m26/57/74-77: each tiny critical hold starts a guide with a
# plain trace at its tip. Keep its accent on the guided SLIDE.
for m, x in [(26.375, 4), (26.875, 7), (57.5, 0), (74.5, 9),
             (75.125, 5), (76.5, 0), (77.125, 5)]:
    e.long(m, x).ex = True

# m29-39: the very short runs continue the previous tap or tail
# across the middle. Both flicks go the way the hand is moving.
for m, x, way in [(29.2708, 5, 'R'), (29.7708, 5, 'L'),
                  (31.1458, 5, 'L'), (35.2708, 4, 'R'),
                  (39.2604, 8, 'L')]:
    e.note(m, x).flick = way

# m45-55/66-70/82: a directed release followed four ticks later by
# a trace at the edge is one outward sweep. Give the lift to the
# outside flick, clear of the held keys, including the paired exits.
for left, ends in [(True, [45.25, 47.25, 49.5, 53.25, 55.25, 68.25, 70.25, 82.25]),
                   (False, [45.5, 47.25, 49.25, 53.5, 55.25, 66.25, 82.5])]:
    for m in ends:
        tail = e.long(m, 5 if left else 11, end=True)
        n = e.note(m + 4/384, 0 if left else 15)
        n.air, tail.air = tail.air, ''
        n.cell, n.width = (0, 3) if left else (13, 3)

# m48/56: the two inward sweeps share just one central trace. Let
# the left hand take it off centre so opposite motion cannot cancel.
for m in [48.125, 56.125]:
    e.place(m + 8/384, 5, 5, 5)

# m58/85: the left pulse in the empty lane and the two sweeping
# arcs over the shutter have no judged end. Draw only the artwork.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(58.375), e.t(85.875)):
        e.c.crushes.extend(trail(g))

# m80: the left flick fans out over a guide while the right hand
# takes the S-curve. End the lift before the next left tap.
e.line(80.75, 0, 81.125)
e.c.lines[-1].points[-1] = (e.t(81.125), 0, 2, 5, True)

# m100: each real critical tap has an UP trace on top of it.
# One lift per hand, narrowing along the guides into the rest.
e.clear(100.875, 101)
for x, edge in [(0, 0), (8, 14)]:
    e.add('CHR', 100.875, x, 8)
    e.line(100.875, x, 102)
    e.c.lines[-1].points[-1] = (e.t(102), edge, 2, 5, True)


# 34: the two taps on the right each slide a step to the left.
# The first goes alongside a separate curve.
e.flow(34.125, 34.40625)

# 5-10: sustain the flicks over the offbeats on the other side. Land on
# the next tap for that hand.
for m, x, y in ((5.25, 11, 8), (6.25, 11, 11), (7.25, 0, 4), (7.75, 11, 8), (9.25, 0, 4),
                (10.25, 0, 0), (10.75, 0, 0)):
    e.line(m, x, m+0.25, y)
# 21-30: sustain the flicks over the long notes on the other side. Land
# on the next hit for that hand.
for m, x, y in ((21, 0, 4), (25, 0, 4), (27, 3, 0), (30.625, 11, 8)):
    e.line(m, x, m+0.25, y)
# 38 and 40: carry the right-hand flicks to the next hits while the
# left hand takes the long notes.
for m, x, y in ((38.625, 11, 8), (40.875, 11, 9)):
    e.line(m, x, m+0.25, y)
# 40: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(40.125, 0, 40.5, 0)
# 62: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(62.75, 12, 63, 11)
# 69, 75 and 77: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((69.625, 11, 8), (75.625, 0, 3), (77.625, 11, 8)):
    e.line(m, x, m+0.25, y)
# 88, 89 and 90: alternate the flicks, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((88.875, 0, 4), (89.875, 11, 8), (90.875, 0, 4)):
    e.line(m, x, m+0.25, y)

# 79.125: carry the one-tick gold pickup around the right
# wall to the up beside the left tap. Lift both hands together.
e.guide_up(79.125, 5, 79.375)
save(e, 750, 31)
