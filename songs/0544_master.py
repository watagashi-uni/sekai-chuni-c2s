"""妄想アスパルテーム MASTER"""
from song import *
e = start()
# 6 and 80: the gold taps stay down, then lift. The next
# ordinary hits move outward on the ground and lift only
# at the last trace. Mirror the two sides of the chart.
e.c.lines.clear()
for m, x, start, mid, end in ((6, 11, 7, 9, 12), (80, 0, 5, 3, 0)):
    e.cut(m, x)
    e.cut(m + .25, x)
    e.hold(m, m + .25, x, 5, ex=True, air='AIR')
    e.cut(m + .5, start)
    e.cut(m + .75, end)
    e.glide(4, (m + .5, start), (m + .625, mid), (m + .75, end), air='AIR')
    e.air(m + 1.125, x)

# 12 and 76: the one-key shakes take place on the floor.
# At 76 keep the left flick separate from the right strip
# which is already held through the entire shake.
e.cut(12, 0)
e.cut(12.25, 0)
e.slide(*[(12 + i/24, i%2, 4) for i in range(7)])
e.air(76, 1, 'AUL')
e.cut(76.25, 7)
e.long(76, 7, end=True).points.extend(
    (e.t(76 + i/24), 7 + i%2, 4, True) for i in range(1, 7))

# 16 and 64: two distinct strokes to the right, one per hand.
for n in e.c.notes:
    if n.kind == 'FLK' and n.tick // 384 in (16, 64): n.flick = 'R'
# At 16 the first brush can reach the next hand's tap
# 44 ms early. Keep that attack as gold, as it is at 64.
e.kind(16.125, 8, 'CHR')
# 23 and 51: three trace pickups on the opposite edge of
# the previous tip. Keep the relays and allow a rolling start.
for i in (1, 2, 3):
    e.long(23 + i/4, 1).ex = True
    e.long(51 + i/4, 12).ex = True
# 28 and 34: gold hits launch the two short returns.
e.long(28, 12).ex = True
e.long(34, 1).ex = True
# 43 and 50: land after the raised accent and alternate
# hands on the two full-width up flicks.
e.line(43.375, 8, 43.75, 12)
e.air(50.25, 7)
# 60: follow the held strip through the sweep, then lift right.
e.long(60.25, 12, end=True).air = 'AUR'
# 69, 71 and 73: keep the repeated side flicks with the
# opposite hand on the taps or the other strip.
for m, k, side in ((69.375, 11, 'AUR'), (71.875, 11, 'AUR'), (73.875, 1, 'AUL')):
    e.air(m, k, side)
# 82: one two-key pickup splits in two. No extra tap.
e.cut(82, 7)

# 9, 13, 40, 67 and 77: keep both hands up from the lifts to the next
# pair of hits.
for m, x, y in ((9.75, 0, 5), (9.75, 11, 12), (13.75, 0, 0), (13.75, 11, 7), (40, 0, 0), (40, 11, 13),
                (67.75, 0, 0), (67.75, 9, 9), (77.125, 0, 0), (77.125, 9, 13)):
    e.line(m, x, m+0.25, y)
# 22: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((22.25, 8, 12), (22.5, 0, 0)):
    e.line(m, x, m+0.25, y)
# 36: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(36, 0, 36.25, 0)
# 36 and 40: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((36.75, 0, 0), (40.75, 11, 13)):
    e.line(m, x, m+0.5, y)
# 74 and 76: carry the left-hand flicks to the next hits while the
# right hand takes the long notes.
for m in (74, 76):
    e.line(m, 0, m+0.25, 0)
save(e, 544, 30)
