"""アイ MASTER"""
from song import *
e = start()
# 1-7: each lifted hand has a beat to return to the
# outside jack. The centre attacks belong to its partner.
for m, x in ((1, 11), (2, 0), (3, 11), (4, 0), (5, 0), (6, 11), (7, 0)):
    if m < 5:
        e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, x)

# 15-16: travel with the two raised hands between the
# outside pairs. Keep the middle up separate.
for x, y in ((0, 5), (5, 11)):
    e.line(15.875, x, 16.125, y)
for x, y in ((0, 0), (5, 11)):
    e.line(16.375, x, 16.625, y)

# 16 and 53: both long sweeps already follow the straight
# guides. Keep the corner at 53.75 and the leftward lift
# at each exit, with no second press on the tip.
for m, x in ((16.75, 11), (53.5, 0)):
    arm = e.long(m, x)
    arm.ex, arm.air = True, 'AUL'

# 17-23: the centre taps reach the adjacent trace in
# under 20 ms. Sweep away from the opposite hand, leaving
# all its offbeat taps and short arms in place.
for i in range(13):
    n = e.note(17.25+i/2+1/64, 8 if i%2 else 3)
    n.kind, n.flick = 'FLK', 'R' if i%2 else 'L'

# 35: keep the held expansion under the growing independent
# accents. Lift at full width and land on the next up.
e.line(35.875, 0, 36.125, 0)

# 37 and 45: flick out from the two tips with the releasing
# hand. Restrict the first moving beat to the space past
# the tip, leaving the other hand's new attack intact.
for m, right in ((37.625, True), (37.875, False), (45.625, False), (45.875, True)):
    e.place(m+1/64, 8 if right else 3, 11 if right else 2, 3)
    e.place(m+1/32, 11 if right else 0, 12 if right else 0, 4)

# 43: both ends lift before the next pair.
e.line(43, 0, 43.25, 5)
e.line(43, 5, 43.25, 11)

# 51-53: follow the two parallel steps left and their
# mirrored return, retaining the individual ups at rest.
for m, a, b, x, y in ((51.875, 5, 11, 3, 8), (52.125, 3, 8, 0, 5),
                       (52.875, 0, 5, 3, 8), (53.125, 3, 8, 5, 11)):
    e.line(m, a, m+.25, x)
    e.line(m, b, m+.25, y)

# 14 and 15: alternate the slide releases, starting on the right. Leave
# the offbeats to the opposite hand.
for m, x in ((14.125, 11), (15.125, 0)):
    e.line(m, x, m+0.25, x)
# 39 and 47: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x in ((39, 11), (47, 0)):
    e.line(m, x, m+0.25, x)
# 39 and 47: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((39.375, 0), (47.375, 11)):
    e.line(m, x, m+0.25, x)
# 40 and 48: alternate the slide releases, starting on the right. Leave
# the long notes to the opposite hand.
for m, x, y in ((40.5, 11, 8), (48.5, 0, 4)):
    e.line(m, x, m+0.25, y)
# 41, 42, 49, 50 and 64: bring each raised hand back on its next tap
# after the gap.
for m, x, y in ((41.5, 11, 11), (42, 0, 0), (49.5, 0, 0), (50, 11, 12), (64.25, 11, 8)):
    e.line(m, x, m+0.25, y)
save(e, 616, 29)
