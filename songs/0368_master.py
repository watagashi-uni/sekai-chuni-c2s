"""アイムマイン MASTER"""
from song import *
from draft import glide_points
e = start()
e.c.lines.clear()
# 4 and 18: meet the next centre tap, then reopen both arms.
e.line(4.5, 7, 4.875, 7)
for x in (0, 11):
    e.kind(18, x, 'CHR')
    e.line(18, x, 18.25, x)
# 19-21: after each short vibration, keep the lifted hand
# up to its next note. Both hands rise on the alternating chords.
e.line(19.75, 9, 20, 11)
e.long(20.5, 4).ex = True
e.line(20.25, 5, 20.5, 4)
e.line(20.25, 11, 20.5)
e.line(20.75, 4, 21, 0)
e.long(21.5, 1).ex = True
e.line(21.25, 0, 21.5, 1)
e.line(21.25, 8, 21.5)

# 21-23: the moving left arm runs through the four wide beats.
# Guard the first three. The fourth starts the rising right
# branch, so show that single gold head just beside the left hand.
for m in (21.75, 22, 22.25):
    e.kind(m, 0, 'CHR')
e.cut(22.5, 0)
r = e.long(22.5, 5)
r.points[:1] = [(r.tick, 9, 4, True), (r.tick+2, 5, 4, False)]
r.ex = True

# 23-24: both arms of the narrow split have a step in the
# flash. Give each its own side of the shared centre, and
# remove the silent fill already covered by the left arm.
e.drop(23+365/384, 1)
for arm in e.c.longs:
    if arm.tick == e.t(23.875):
        x = 7 if arm.points[1][1] < 7 else 8
        arm.points[0] = (arm.tick, x, 1, True)
        arm.ex = True
e.long(24.875, 7).ex = True

# 26: hold each outside trace column while the other hand
# strikes twice in the middle. These are stationary floor notes.
for m, x in ((26.5, 12), (26.75, 0)):
    e.cut(m, x)
    e.cut(m+.1875, x)
    e.hold(m, m+.1875, x, 4)

# 30, 42, 44 and 55-63: let the actual ups meet the next
# chord or arc. The fast lateral flick pairs at 36-38 stay free.
for x, y in ((0, 0), (11, 5)):
    e.line(30.25, x, 30.5, y)
# 37: the two traces both travel left, even over the middle.
e.note(37.25+1/64, 7).flick = 'L'
# 55: a wide touch on the right arc can brush the new head.
e.long(55, 5).ex = True
e.long(42.5, 5).ex = True
e.long(44.5, 11).ex = True
for m, x, y in ((42.25, 0, 5), (44.25, 11, 11), (55.25, 0, 0),
                (55.25, 13, 8), (63.25, 0, 0), (63.25, 12, 8)):
    e.line(m, x, m+.25, y)
# 61: land in the middle after the widening hits. Leave the outside
# red tap clear as the hands split again.
e.line(61, 0, 61.25, 7)

# 68-70: one hand plays four air accents while the other steps
# back and forth without lifting. Each 56 ms link starts on
# the real attack or the last held position. Mirror at the handoff.
for m, a, b in ((68.5, 12, 7), (69.5, 5, 0)):
    e.cut(m, a)
    path = [(e.t(m), a, 4, True)]
    for i, x in enumerate((b, a, b, a)):
        t = m+i/4
        e.cut(t+1/64, 9 if m == 68.5 else 3)
        held = e.long(t+1/32, x)
        path.extend(held.points)
        e.c.longs.remove(held)
    e.c.longs.append(Long('SLD', path, air=held.air))

# 75-76: the same hand repeats its curve on the following
# traces. Continue through the old tip, then lift at the edge.
for m, x, a, b, way in ((75.5, 0, 3, 5, 'AUL'), (76, 11, 8, 6, 'AUR')):
    arm = e.long(m, x)
    e.clear(m+.25, m+.51, ('FLK',))
    knots = [(e.t(m+.25+i/16), p) for i, p in enumerate((x, a, b, a, x))]
    arm.points.extend(glide_points(knots, 5, set())[1:])
    arm.air = way

# 1: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(1, 12, 1.375, 12)
# 16: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(16.5, 12, 16.6875, 8)
# 82: open out from the paired flicks to the next chord.
e.line(82.25, 0, 82.5, 0)
e.line(82.25, 8, 82.5, 12)
save(e, 368, 29)
