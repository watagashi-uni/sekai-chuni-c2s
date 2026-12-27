"""コールボーイ MASTER"""
from song import *
e = start()
e.c.lines.clear()
e.c.crushes.clear()
# 0 and 5: return the real lifts onto the pickup notes.
for a, x, b, y in ((.25, 5, 11/24, 3), (.25, 11, .5, 11),
                   (.75, 0, 1, 4), (.75, 5, 23/24, 9), (5.75, 0, 6, 5)):
    e.line(a, x, b, y)

# 9: the three centre pulses stay inside the old tip.
# Keep that hand down and lift on the last pulse.
e.clear(9.75, 9.9, ('FLK',))
arm = e.long(9.625, 0)
arm.points.extend([(e.t(9.8125), 5, 6, True), (e.t(9.875), 5, 6, True)])
arm.air = 'AIR'

# 15, 19 and 36: the two real lifts in the rests lead
# to straight crossing strokes on the floor. The middle
# trace belongs to both arms. Lift outwards at their ends.
for a in (15.75, 19.75, 36.75):
    e.clear(a, a+.26)
    for x, y, mid, way in ((0, 11, 4, 'AUR'), (11, 0, 7, 'AUL')):
        e.slide((a, x, 5), (a+1/11, mid, 5),
                (a+.25-1/11, 11-mid, 5),
                (a+.25, y, 5), ex=True, air=way)
        if a != 36.75:
            e.kind(a-.25, x, 'CHR')
            e.line(a-.25, x, a, x)

# 21 and 38: eight wide traces shift together, then only
# the inner edge moves. Keep the envelope in two strokes.
for m, a, b, c in ((21.75, 0, 5, 11), (38.75, 5, 0, 0)):
    e.clear(m, m+.26)
    e.slide((m, a, 11), (m+.125, b, 11), (m+.25, c, 5), ex=True)

# 30 and 48: two long straight sweeps, with the original ups.
for m, x, y in ((30.75, 11, 0), (48.25, 0, 11)):
    e.cut(m, x)
    e.cut(m+.25, y)
    e.slide((m, x, 5), (m+1/11, 7 if x else 4, 5),
            (m+.25, y, 5), air='AIR')
# 26 and 44: a contact on the tip brushes the new pickup.
e.kind(26.5+1/24, 0, 'CHR')
e.kind(44+1/24, 12, 'CHR')

# 49: the second arm lifts independently at the far edge.
for arm in e.c.longs:
    if arm.tick == e.t(49.5):
        x = 3 if arm.points[-1][1] == 0 else 8
        arm.points[:1] = [(arm.tick, x, 5, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
        arm.ex = True

# 54: taper from the wide real hit, then follow the trace
# staircase left. The other hand takes the last gold key.
e.cut(54, 8)
e.clear(54, 54.3, ('FLK',))
e.slide((54, 8, 8), (54+1/32, 9, 5), (54+5/32, 4, 5), (54.25, 0, 5), ex=True)

# 9 and 17: alternate the slide releases over the rests, starting on
# the centre.
for m, x, y in ((9.875, 5, 8), (17.125, 3, 0), (17.375, 7, 9)):
    e.line(m, x, m+0.125, y)
# 32 and 50: the paired flicks lead to a single wide hit. Keep both
# hands up to that beat.
for m in (32.5, 50):
    e.line(m, 0, m+0.125)
    e.line(m, 8, m+0.125, 8)
# 33 and 35: bring both hands in from the outer flicks to the narrower
# chord.
for m, x, y in ((33.125, 0, 5), (33.125, 12, 9), (33.625, 0, 3), (33.625, 12, 7), (35.25, 0, 0),
                (35.25, 11, 8)):
    e.line(m, x, m+0.125, y)
# 36: carry the paired flicks over the gap to the two new heads.
e.line(36.5, 0, 36.75, 0)
e.line(36.5, 11, 36.75, 11)
save(e, 505, 29)
