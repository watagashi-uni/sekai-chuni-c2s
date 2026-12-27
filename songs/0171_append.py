"""カゲロウデイズ APPEND"""
from song import *
e = start()
# 1.25-1.625: wide trace flicks up every 1/8 over a held slide that ends flicking up: FLKs over it (draft),
# the free hand rubs them; the slide's end lifts.
# 3.5: check.py's 3 hands are two: a key 8 wide between two edge keys, each hand takes a side and half of it.
# 38-39.5: four critical taps over the whole width, in pairs 1/8 (0.15 s) apart, with a flick on one half
# or the other. From 38.75 PJSK puts those flicks on zero-length slide ends without heads over the taps,
# which the draft drops: they are put back. A hand flicks up once a pair, on the second tap (AIRs of one
# hand at least 0.25 s apart); the draft's AIRs on the first taps of 38 and 38.375 go too.
e.air(38, 1, ''); e.air(38.375, 9, '')
for m, keys, air in ((38.875, (1, 5), 'AUL'), (39.25, (9, 13), 'AUR'), (39.5, (1, 5), 'AUL'), (39.5, (9, 13), 'AUR')):
    for key in keys: e.air(m, key, air)
# m81: the left hand is already down. Its strip expands
# twice, not three new attacks on top of a held lane. Put
# the original trace heads on that strip as visible steps
# and leave the two independent taps in the space it opens.
hold = e.long(80.875, 6)
body = e.long(81 + 3/128, 6)
e.drop(81.25 + 3/128, 4)
e.drop(81.5 + 3/128, 4)
e.c.longs.remove(hold)
body.points.insert(0, hold.points[0])
body.points = [q for q in body.points if q[0] != e.t(81.5 + 2/128)]
for m, x, w in ((81.25, 3, 5), (81.5, 0, 8)):
    body.points.append((e.t(m + 3/128), x, w, True))
body.points.sort()

# On the right, three quick leftward brushes run up to
# the held keys. Keep their leading edges wide enough to catch
# the fast stroke even when a single finger crosses the lane.
e.clear(81, 81.6, keys=(5, 16))
for m, x, w, first, second in ((81, 13, 3, (10, 4), (8, 5)),
                               (81.25, 11, 5, (8, 5), (7, 5)),
                               (81.5, 8, 8, (8, 5), (7, 5))):
    e.add('CHR', m, x, w)
    e.add('FLK', m + 1/128, *first, flick='L')
    e.add('FLK', m + 2/128, *second, flick='L')
# 115.5: the last note is a full-width critical trace flicked up where the two edge holds end: both hands
# lift off their holds. Not a FLK on the two ends.
e.cut(115.5, 8)
for key in (1, 14): e.long(115.5, key, end=True).air = 'AIR'

# 4, 6 and 90: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((4, 0, 4), (4.5, 12, 8), (6, 0, 3), (6.5, 12, 9), (90.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 5: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((5, 0, 3), (5.5, 12, 8)):
    e.line(m, x, m+0.375, y)
# 24: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(24, 11, 24.25, 12)
# 26-30: carry the right-hand slide releases to the next taps while the
# left hand takes the long notes.
for m, x, y in ((26, 11, 12), (28, 11, 11), (29, 11, 11), (30, 11, 9)):
    e.line(m, x, m+0.25, y)

# 43 and 51: mirror the side flicks. Both fingers lift together at the
# edges. On the two inner pairs only the outer key rises, leaving 300
# ms between lifts for each hand.
for m, x, way in ((43, 4, 'AUL'), (43.125, 9, 'AUR'), (51, 12, 'AUR'), (51.125, 3, 'AUL')):
    e.air(m, x, way)
save(e, 171, 33)
