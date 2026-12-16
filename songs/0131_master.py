"""初音ミクの激唱 MASTER"""
from song import *
e = start()
# PJSK's MASTER has no traces, no guides and no headless long notes; every flick keeps its AIR (none
# closer than 0.25 s for a hand). The swinging slides (4-10, the O at 25, the X at 27 and 103.25, the
# sways at 51.5-52.75, 55-62 and 109.25-110.75, the helix at 85.25-86.75) are moves a hand follows,
# kept as they are. What shakes is straightened:


def hold(l):
    """A long note that shakes in place as a HOLD where it starts, to its end (its AIR stays)."""
    t, cell, w = l.points[0][:3]
    l.kind, l.points = 'HLD', [(t, cell, w, True), (l.last, cell, w, True)]


# 38.25-38.5, 38.75-39: a slide (8-12, then 0-8 with its flick up) that jumps by 1.3 keys and back every
# 12 ticks (0.04 s) between the other hand's 1/16 keys: an effect. A HOLD where it starts.
hold(e.long(38.25, 9)); hold(e.long(38.75, 1))
# 53-54.5: an 11-key slide that swings by 5.3 keys every 1/32 (0.04 s) for 1.8 s, nothing else played:
# an effect no hand follows. A HOLD for both hands where it starts (3-14).
hold(e.long(53, 5))
# 122.25-126.25: the last slide jumps to a new place on each bar (8, 11, 5, 11) and in between shakes by
# 1.3 keys every 16 ticks (0.05 s): the jumps stay (16 ticks each, as in PJSK), the shaking goes.
# From 126.25 (the stair down to 7 and the slow drift to the right edge) it is as PJSK has it.
l = e.long(122.25, 9)
l.points = [(e.t(122.25), 8, 4, True), (e.t(123.25) - 16, 8, 4, False), (e.t(123.25), 11, 4, True), (e.t(124.25) - 16, 11, 4, False),
            (e.t(124.25), 5, 4, True), (e.t(125.25) - 16, 5, 4, False), (e.t(125.25), 11, 4, True)] + [q for q in l.points if q[0] >= e.t(126.25)]
save(e, 131, 35)
