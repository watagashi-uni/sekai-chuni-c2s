"""キャットラビング MASTER"""
from song import *
e = start()
# 8 and 74: both branches have releases. Enter each on
# its own half of the head, then follow the original curves.
for arm in e.c.longs:
    if arm.tick not in (e.t(8.5), e.t(74)):
        continue
    w = 3 if arm.tick == e.t(8.5) else 2
    x = 8-w if arm.points[1][1] < arm.points[0][1] else 8
    arm.points[:1] = [(arm.tick, x, w, True), (arm.tick+2, *arm.at(arm.tick+2), False)]
    arm.ex = True

# 29: the hands converge. One remains down until the centre
# up and comes back on the next narrow slide.
e.c.crushes.clear()
e.cut(29.5, 7)
arm = e.long(29.125, 1)
arm.points.append((e.t(29.5), 7, 2, True))
e.long(30, 7).ex = True
e.line(29.5, 7, 30, 7)
# 31, 33 and 35: both hands stay up to the next paired entry.
e.kind(35.75, 12, 'CHR')
e.long(32, 7).ex = True
e.long(34, 1).ex = True
for m, x, y in ((31.75, 5, 7), (31.75, 12, 12), (33.75, 1, 1),
                (33.75, 8, 7), (35.75, 5, 7), (35.75, 12, 12)):
    e.line(m, x, m+.25, y)

# 37: keep the centre squeeze and show the pulse in the middle.
arm = e.long(37.125, 5)
arm.points[2] = (e.t(37.1875), 5, 6, True)

# 49: the right hand moves fast enough to flick from each
# attack. Alternate the directions while the left hand lifts.
for m in (49, 49.5):
    for i, x in ((1, 9), (2, 7)):
        e.note(m+i/64, x).flick = 'L'

# 62: six separate critical pulses with no connecting guide.
# Keep every beat. Allow the hand to travel across the steps.
for m, x in ((62.125, 11), (62.5, 3)):
    e.kind(m, x, 'CHR')

# 5, 21, 34 and 60: protect the neighbouring hits from
# a wide finger on the previous tap or the moving end.
for m, x in ((5.875, 5), (21.8125, 9), (34.375, 9),
             (34.875, 4), (60.0625, 4)):
    e.kind(m, x, 'CHR')

# 2-8: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((2, 8, 8), (3, 0, 5), (4, 11, 8), (6, 0, 5), (7, 11, 8), (8, 0, 5)):
    e.line(m, x, m+0.25, y)
# 26 and 71: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x in ((26.5, 0), (71.5, 11)):
    e.line(m, x, m+0.25, x)
# 28 and 73: alternate the slide releases, starting on the right. Leave
# the ground notes to the opposite hand.
for m, x, y in ((28, 9, 11), (73, 0, 0)):
    e.line(m, x, m+0.25, y)
# 42 and 43: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((42, 8, 8), (43, 0, 3)):
    e.line(m, x, m+0.25, y)
# 42 and 43: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((42.5, 5, 3), (43.5, 8, 8)):
    e.line(m, x, m+0.25, y)
save(e, 491, 29)
