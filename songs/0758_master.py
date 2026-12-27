"""ラプス MASTER"""
from song import *
e = start()
D = 1/384

# 3 and 7: two arms open from one head in the middle. Each hand gets
# its half.
for m in (3.875, 7.875):
    for arm in [l for l in e.c.longs if l.tick == e.t(m) and l.points[0][1] == 5]:
        right = arm.points[1][1] > 5
        arm.points[:1] = [(arm.tick, 8 if right else 5, 3, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 4-24: a trace 16 ms after each tail is a swipe out of it, onwards
# or back to the middle. A flick on the keys beside the tail only, in
# the direction of the hand; the draft struck most of them as gold
# taps, partly on the keys just let go, and left the one at 15.5 out.
for m, x, w, way in ((4.5+6*D, 1, 2, 'L'), (4.5+6*D, 13, 2, 'R'), (8.25+6*D, 3, 2, 'R'),
                     (9.5+4*D, 1, 5, 'L'), (11.5+4*D, 10, 3, 'R'), (13.5+4*D, 10, 5, 'R'),
                     (15.5+4*D, 3, 2, 'L'), (17.5+4*D, 5, 4, 'R'), (18.5+4*D, 5, 4, 'R'),
                     (19.5+4*D, 7, 4, 'L'), (20.5+4*D, 7, 4, 'L'), (21.5+4*D, 11, 4, 'R'),
                     (22.5+4*D, 1, 4, 'L'), (23.5+4*D, 1, 4, 'L'), (24.5+4*D, 11, 4, 'R')):
    e.clear(m, m+D, keys=(0, 8) if x+w/2 < 8 else (8, 16)) if m < 5 else e.clear(m, m+D)
    e.add('FLK', m, x, w, flick=way)

# 16 and 28: guides that only fade behind a tail or lead on to the
# next head. 33-35: four guides over the whole field, one more every
# half measure, all to 35, while nobody plays. The two edges once,
# and a line across where the light comes back.
e.c.crushes = []
for x in (0, 16): e.draw((33+D, x), (35, x), color='YEL')
for m in (33.5, 34, 34.5): e.draw((m, 0), (m, 16), color='YEL')

# 44 and 46: the hand that is not lifted drags its tap 4 cells aside
# in 0.19 s, two traces on the way, as it does from a tap to a single
# trace at 44.875. One short SLIDE, no flicks beside the other hand.
for m, *pts in ((44, (5, 6), (4, 4), (3, 2)), (44.25, (4, 5), (3, 4), (1, 3)), (44.5, (3, 5), (1, 4), (0, 3)),
                (46, (5, 6), (8, 4), (11, 2)), (46.25, (7, 5), (9, 4), (12, 3)), (46.5, (8, 5), (11, 4), (13, 3))):
    e.cut(m+1/16, pts[0][0])
    e.clear(m+1/8, m+3/16+D, ('FLK',))
    e.slide(*((m+i/16, *p) for i, p in enumerate(pts, 1)))

# 47: gold taps with guides out and back, a trace every sixteenth, the
# hands in turn. None of them is a flick, so no AIR line: one SLIDE a
# hand, a step on each trace, turning at the third.
e.c.lines.clear()
e.clear(47, 48+D, ('CHR',))
for m, *pts in ((47, (11, 5), (9, 4), (7, 4), (9, 4), (12, 4)), (47.25, (0, 5), (3, 5), (5, 6), (3, 5), (0, 5)),
                (47.5, (11, 5), (8, 4), (4, 5), (8, 4), (11, 5)), (47.75, (0, 5), (4, 5), (8, 5), (4, 5), (0, 5))):
    e.slide(*((m+i/16, *p) for i, p in enumerate(pts)), ex=True)

# 49 and 66: the last two full-width gold hits are 93 ms apart.
# Release the unjudged end of the fan just before the first one
# so the beat and the pickup both read as fresh presses.
for m in (49.875, 66.875):
    e.restrike(m, 8)

# 50 and 67: the scroll flies for a measure, and the guides from the
# last strike stand on the field as walls that close in on the next
# head, or cross over to the next two. Draw their edges.
e.draw((49.9375, 0), (50, 4), (51, 6.67), (51.625, 6.67), color='YEL')
e.draw((49.9375, 16), (50, 12), (51, 9.33), (51.625, 9.33), color='YEL')
e.draw((66.9375, 0), (67, 4), (68, 2.67), (68.625, 2.67))
e.draw((67, 12), (68, 5.33), (68.625, 5.33))
e.draw((67, 4), (68, 10.67), (68.625, 10.67), color='YEL')
e.draw((66.9375, 16), (67, 12), (68, 13.33), (68.625, 13.33), color='YEL')

# There, two hands start from one narrow head and end in another. The
# keys on either side of the middle for each.
for arm in [l for l in e.c.longs if l.tick == e.t(51.625)]:
    arm.points[0] = (arm.tick, 8 if arm.points[-1][1] > 8 else 6, 2, True)
    arm.ex = True
for arm in [l for l in e.c.longs if l.tick == e.t(68.625)]:
    x = 8 if arm.points[0][1] > 8 else 6
    arm.points = arm.points[:1] + [(t, x, 2, show) for t, _, _, show in arm.points[1:]]
    arm.ex, arm.air = True, 'AIR'

# 36, 38, 40: the curve ends on a flick outwards, for the gold tap of
# the next measure on the same side. 48 and 65: the wide up before the
# widening strip. 51 and 68: both hands up for the downbeat.
e.long(52, 0).ex = e.long(69, 1).ex = True
for m, x, y in ((36.75, 0, 1), (38.75, 11, 9), (40.75, 0, 1), (48.75, 0, 0), (65.75, 7, 9)):
    if m in (48.75, 65.75): e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)
e.line(51.75, 3, 52, 0)
e.line(51.75, 11, 52, 8)
e.line(68.75, 6, 69, 1)
e.line(68.75, 8, 69, 7)

# 77: the gold tap is the head of the last strip, not a second key.
e.cut(77, 8)
e.long(77, 8).ex = True

# 42 and 59: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((42.75, 0, None), (42.75, 8, 12), (59.75, 0, 0), (59.75, 8, None)):
    e.line(m, x, m+0.25, y)
# 72: keep both hands up from the lifts to the next pair of hits.
e.line(72.75, 0, 73, 0)
e.line(72.75, 11, 73, 12)

# 35: all four drawn fans end together on one critical up.
# Use the full-width lift when the light returns.
e.kind(35, 0, 'CHR')
e.air(35, 0)
save(e, 758, 29)
