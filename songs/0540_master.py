"""虚無さん MASTER"""
from song import *
from draft import span, trail
e = start()

# 3: the widening guide ends on an up. Keep the actual pulse
# and a straight expanding outline instead of the lane rounding.
e.drop(3.625, 7)
e.slide((3.625, 7, 2), (3.625+5/48, 0, 16), (3.75, 0, 16), air='AIR')

# 5 and 27: return the raised hand on the next chord.
e.line(5.75, 8, 6, 12)
e.kind(27.75, 11, 'CHR')
e.line(27.75, 11, 28, 12)

# 15: the rapid narrowing accents finish on the outer edge
# of the same hand's strike. Keep one directional swipe.
for m, x, w, way in ((15, 11, 5, 'R'), (15.25, 0, 5, 'L'),
                      (15.5, 12, 4, 'R'), (15.625, 0, 4, 'L')):
    e.add('FLK', m+1/64, x, w, flick=way)

# 16 and 20: shield the strikes next to each inward swipe.
# 20: the matching stroke from the right travels left.
e.kind(16.3125, 12, 'CHR')
e.kind(20.3125, 0, 'CHR')
e.note(20.25+1/64, 5).flick = 'L'

# 22-23: the centre is held throughout the guide and the
# jump. The apparent full-width re-attacks are all silent
# heads. Preserve every flash on one continuous path.
e.clear(22, 23)
arm = e.long(23, 0)
arm.points[:0] = [(e.t(22), 7, 2, True), (e.t(22.25), 7, 2, True),
                  (e.t(22.5), 7, 2, True), (e.t(22.6875), 7, 2, True),
                  (e.t(22.875), 7, 2, True)]
arm.ex = False
e.c.longs = [l for l in e.c.longs if not e.t(23.25) < l.tick < e.t(23.5)]
arm.points.extend((e.t(23+i/24), 0, 16, True) for i in range(8, 13))

# 32-37: the broad arm starts while the other is shaking.
# Let each new hand enter on the side it is moving towards.
# Keep the complete flare after the first two ticks.
for arm in e.c.longs:
    if e.t(32.75) <= arm.tick <= e.t(37.25) and arm.points[0][2] == 16:
        x = 0 if arm.points[-1][1] < 8 else 10
        arm.points[:1] = [(arm.tick, x, 6, True),
                          (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 38: the taper is the continuation of the original full
# release. The stationary middle hold then lifts through a
# single widening wave. One plate for each repeated up,
# with a half-second rest before the next ground strike.
e.drop(38+5/384, 0)
arm = e.long(37.75, 7)
arm.points.extend([(e.t(38.0625), 0, 9, True), (e.t(38.125), 0, 3, True)])
arm.air = 'AIR'
e.drop(38+19/48, 4)
ups = [(n.tick/384, *span(n.cell, n.width), 5) for n in e.source.notes
       if e.t(38.375) < n.tick <= e.t(38.75) and n.trace and n.flick == 'U']
e.line(38.375, 4, 38.75, via=[(38+23/48, 4, 8, 5), (38.5, 0, 16, 5)])
e.c.lines[-1].points[-1] = (e.t(38.75), 0, 16, 5, True)
e.plates(*ups)

# 40 and 42: the alternating ups share a wide contact area.
# Stay in the air through the tremolo. The immediate return
# and the final speed jump leave no room for a stack of plates.
# Keep every 43 ms turn in the outline. Mark the midpoint and
# the release so that each arm motion has a full 261 ms.
for m, x in ((40.75, 0), (42.75, 8)):
    e.clear(m, m+.25+1/384, ('FLK',))
    e.add('CHR', m, x, 8)
    via = [(n.tick/384, *span(n.cell, n.width), 5, n.tick == e.t(m+.125))
           for n in e.source.notes if e.t(m) < n.tick < e.t(m+.25)
           and n.trace and n.flick == 'U']
    e.line(m, x, m+.25, via=via)
# 41: finish the left up beside the next HOLD head at 5-12.
e.action_span(41, 0, 5)

# 43: retain the final disappearing guide without a new head.
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(43):
        e.c.crushes.extend(trail(g))

# 4 and 6: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((4.75, 8, 8), (6.75, 0, 4)):
    e.line(m, x, m+0.125, y)
# 16 and 20: carry the centre flicks across the gaps to the next taps.
for m, x, y in ((16, 5, 4), (20, 5, 8)):
    e.line(m, x, m+0.125, y)
# 24: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(24.5625, 11, 24.75, 12)
# 29: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(29.5, 11, 29.6875, 9)
# 32-36: sustain the slide releases over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((32.375, 11, 9), (33.875, 5, 4), (34.625, 3, 3), (36.125, 12, 9)):
    e.line(m, x, m+0.125, y)
save(e, 540, 29)
