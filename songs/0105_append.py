"""ワンスアポンアドリーム APPEND"""
from song import *
from draft import drawing
e = start()
pjsk = load_pjsk(sys.argv[1])
# 4-12: the full-width strip continues one tick after the expansion.
# Stay down through the join and lift at 12. Keep the undulating sides.
e.long(4, 8, end=True).air = ''
# 12.875-15.625, 20-23, 30-33, 36-40: branches depart from a
# common press to draw loops and crescents. They keep their individual
# curves and releases. Protect the shared starting positions.
for l in e.c.longs:
    if not e.t(12.875) <= l.tick < e.t(41):
        continue
    if any(s is not l and s.points[0][:3] == l.points[0][:3] for s in e.c.longs):
        l.ex = True
# 16.75, 17.125: a pair of taps and an upward trace frame the same
# little drawing as at 16. Keep two short holds to lift from, draw
# the four unjudged strokes on them and remove the duplicate taps.
for m, keys in ((16.75, (4, 9)), (17.125, (0, 7))):
    t = e.t(m)
    art = [g for g in pjsk.longs if t < g.tick < t + 48 and g.kind != 'GUIDE']
    assert len(art) == 4 and all(not g.head and not g.end for g in art)
    e.c.crushes.extend(drawing(art))
    e.c.longs = [l for l in e.c.longs if not t < l.tick < t + 48]
    for key in keys:
        e.cut(m, key)
        e.long(m, key).air = 'AIR'
    e.cut(m + .125, 7)
# 26 and 45: one critical tap supplies the narrow head while the
# full-width strips spread underneath. At 29.25 keep all four
# distinct taps as the chord that catches the flickering strip.
# At 26 the right HOLD ends under the same tip. Keep the lift on
# that release while the SLIDE continues into the full-width strip.
e.long(25, 5).air = ''
e.long(25.5, 13).air = 'AIR'
# Fan into the right half at 26 so the other hand can take over
# at the centre. Restore the full strip right behind the chord.
wide = e.long(26, 13)
wide.points[:1] = [(wide.tick, 8, 8, True), (wide.tick + 2, 0, 16, False)]
for m, key in ((26, 0), (45, 6)):
    e.cut(m, key)
for l in e.c.longs:
    if l.tick in (e.t(26), e.t(29.25), e.t(45)):
        l.ex = True
# 42.625: a tap and two traces sit on the centre while both edges
# are held. Rest a finger in the middle until the next strike at 43.
assert e.clear(42.625, 43) == 3
e.hold(42.625, 42.875, 5, 6)
# 55-57: each wider upward trace introduces another strip on the
# same centre keys. One hand can hold all the branches until they
# spread at 57.5. Use the other to lift on each beat and protect
# the heads already under the first hand.
for m in (55, 56, 56.5, 57):
    n = e.note(m, 7, ('FLK',))
    n.kind, n.flick, n.air = 'CHR', '', 'AIR'
    e.long(m, 7).ex = True

# m21/23: five stationary traces lead straight into the
# trace head of the moving strip. One press, then a visible
# relay where the hand starts following the original steps.
for m, x in ((21, 4), (23, 0)):
    stem = e.long(m+.5, x)
    arm = e.long(m+.625, x)
    stem.kind = 'SLD'
    stem.points[-1:] = arm.points
    stem.air = arm.air
    e.c.longs.remove(arm)

# 38: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(38.75, 3, 39, 0)
# 39: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(39.5, 0, 39.75)
e.line(39.5, 8, 39.75, 7)
# 41: bring both hands in from the outer slide releases to the narrower
# chord.
e.line(41.5, 0, 41.875, 3)
e.line(41.5, 11, 41.875, 9)
save(e, 105, 27)
