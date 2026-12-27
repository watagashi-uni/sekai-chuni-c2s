"""バレリーコ MASTER"""
from song import *
e = start()
# 5 and 76: the hand advances only a panel at a time
# beside the other hits. Keep the guided motion through
# the final right up without requiring another rub.
e.c.lines.clear()
for m in (5.875, 76.875):
    e.cut(m, 7)
    e.clear(m, m+.14, ('FLK',))
    e.glide(5, (m, 7), (m+1/24, 8), (m+1/12, 9), (m+.125, 11), air='AUR')

# 11: open the central attack into two held stops.
e.clear(11.5, 11.53)
for x, y in ((5, 0), (8, 11)):
    arm = e.long(11.53125, y)
    arm.kind = 'SLD'
    arm.points.insert(0, (e.t(11.5), x, 3, True))

# 13: stay at the tip through all four pulses and lift.
e.clear(13, 13.26, ('FLK',))
arm = e.long(12.75, 0)
arm.points.extend((e.t(13+i/16), 5, 6, True) for i in range(1, 5))
arm.air = 'AIR'

# 15-16: follow the widening accents with the same hand,
# returning to the outside as the opposite arm plays.
for m, x, y in ((15, 5, 3), (15.25, 3, 0), (16, 0, 0), (16.5, 11, 11)):
    e.line(m, x, m+.25, y)

# 24: two separate ground returns with their own attacks.
# Keep the opposite up on the first and the right exit on
# the second.
for m, x, y in ((24.5, 0, 3), (24.75, 11, 8)):
    e.cut(m, x)
    e.cut(m+.25, x)
    e.glide(5, (m, x), (m+.0625, y), (m+.125, 5), (m+.1875, y),
            (m+.25, x), air='AUR' if x else '')

# 26 and 30: lift both hands through the gap.
e.long(27, 11).ex = True
e.line(26.75, 0, 27, 0)
e.line(26.75, 5, 27, 11)
e.long(30.75, 0).ex = True
for x, y in ((0, 0), (5, 7)):
    e.kind(30.5, x, 'CHR')
    e.line(30.5, x, 30.75, y)

# 28 and 58: slide into the centre from the struck edge.
# The other hand flicks in, meeting the held centre.
for m, x, y, way in ((28, 11, 3, 'R'), (58, 0, 8, 'L')):
    e.cut(m, x)
    e.clear(m, m+.03, ('FLK',))
    arm = e.long(m+1/32, 5)
    arm.points.insert(0, (e.t(m), x, 5, True))
    e.note(m+9/64, y).flick = way

# 38: one continuous out-and-back gesture, with both
# original outward ups on arrival.
e.clear(38.5, 38.76, ('FLK',))
e.cut(38.5, 0)
e.glide(8, *((38.5+i/24, x) for i, x in enumerate((0, 3, 5, 8, 5, 3, 0))), air='AUL')

# 39-40: the full-width flashes are lifts on the outgoing
# tremor. Start each new arm on the opposite side, without
# a full-field flick over both the tip and the new head.
for m, x, y in ((39, 0, 9), (39.25, 9, 0), (39.75, 0, 9)):
    arm = e.long(m, x)
    t = arm.last+1
    e.cut(t/384, 0)
    arm.points[-1] = (t, x, 7, True)
    arm.air = 'AIR'
    e.long(t/384, y).ex = True

# 45: alternate hands to lift at every short release.
for m, x, way in ((45.5, 11, 'AUR'), (45.625, 0, 'AUL'), (45.75, 11, 'AUR')):
    e.long(m, x).air = way

# 51-53: lift together through the gaps. Each hand returns
# to its own side of the next pair.
for m, left, right, x, y in ((51.25, 5, 11, 3, 7), (51.75, 3, 7, 3, 7),
                              (52.25, 3, 9, 7, 9), (52.75, 4, 9, 3, 11)):
    for a, b in ((left, x), (right, y)):
        if e.any(m, a)[3] == 'TAP':
            e.kind(m, a, 'CHR')
        if e.any(m+.25, b)[3] in ('SLD', 'HLD'):
            e.long(m+.25, b).ex = True
        e.line(m, a, m+.25, b)

# 62: the left tip heads straight back along the guide.
# Keep the corner, avoiding a rub next to the following tap.
e.clear(62, 62.51, ('FLK',))
arm = e.long(61.75, 11)
arm.points.extend((e.t(62+i/16), x, 5, True)
                  for i, x in enumerate((3, 5, 8, 11, 8, 5, 3, 0), 1))

# 64: split the one played centre head into the two halves
# of the figure. Keep the meeting point on the way back.
for arm in e.c.longs:
    if arm.tick == e.t(64):
        x = 5 if arm.points[1][1] < 5 else 8
        arm.points[:1] = [(arm.tick, x, 3, True), (arm.tick+3, *arm.at(arm.tick+3), False)]

# 66: both centre attacks lead directly into held sides.
for m, x, y in ((66, 3, 0), (66.125, 8, 11)):
    e.cut(m, 5)
    e.cut(m+1/64, x)
    arm = e.long(m+1/32, y)
    arm.kind = 'SLD'
    arm.ex = y == 11
    arm.points.insert(0, (e.t(m), 5, 6, True))

# 18: alternate the flicks, starting on the right. Leave the long notes
# to the opposite hand.
for m, x in ((18, 11), (18.5, 0)):
    e.line(m, x, m+0.25, x)
# 25-33 and 50: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((25.5, 11, 12), (29.5, 0, 0), (33.5, 11, 11), (50.75, 11, 11)):
    e.line(m, x, m+0.25, y)
# 28 and 58: carry the centre slide releases across the gaps to the
# next holds.
for m in (28.25, 58.25):
    e.line(m, 5, m+0.25, 5)
save(e, 589, 29)
