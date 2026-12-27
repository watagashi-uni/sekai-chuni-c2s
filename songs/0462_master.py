"""レッドランドマーカー MASTER"""
from song import *
from draft import trail
e = start()
# 2-9: the small centre flashes have zero travel. Let the
# free hand touch them without rubbing toward the side taps.
for i in range(16):
    e.kind(2.25+i/2, 7, 'CHR')
# 8: the right hand drops the descending arm, the left
# starts the return. Keep their adjacent heads readable.
arm = e.long(8.5, 5)
arm.points[0] = (arm.tick, 5, 2, True)

# 25: swipe left during the full-width flash while keeping
# the middle hold pressed. The slide lands on the far left.

# 33: after converging, one hand stays in the centre through
# the stationary trace pulses. Keep a visible beat per pulse.
e.drop(33.25, 7)
arm = e.long(32.875, 11)
arm.points.extend((e.t(m), 7, 2, True) for m in (33.25, 33.3125, 33.375))

# 51: both pairs flick away from the outer edge of the
# centre note. The first stroke leaves the hold on release.
# 54-55 and 63: one hand stays up during the other arc.
for m, x, b in ((54, 0, 54.5), (55, 8, 55.5), (63.375, 0, 63.75)):
    if m != 55:
        e.kind(m, x, 'CHR')
    e.line(m, x, b, x)

# 56: lift the two inner strikes, then lift the outside ones.
# The three quick side strokes alternate hands in 86 ms.
for m in (56.125, 56.5):
    e.air(m, 3, 'AUL')
    e.air(m, 8, 'AUR')
e.air(56.875, 0, 'AUL')

# 57: the guide twitches violently while all four traces cover
# the same two lanes. Hold them with one hand. Leave the
# picture unjudged so the other hand can take the triplet.
e.clear(57.125, 57.25)
e.drop(57.21875, 11)
e.hold(57.125, 57.25, 11, 2)
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(57.125):
        e.c.crushes.extend(trail(g))
e.kind(57.75, 7, 'CHR')

# 61: the left hand holds the entire panel on its side.
# The free right hand repeats all six outward lifts.
for i, x in enumerate((8, 5, 4, 3, 1)):
    e.air(61.125+i/8, x, 'AUR')

# 61: protect the second lift from a wide tap on the first.
e.kind(61.25, 5, 'CHR')

# 81: only the central guide has traces. Continue the right
# arm through them, and draw the other hand's unplayed loop.
e.clear(81, 82, ('FLK',))
arm = e.long(80.75, 12)
arm.points.extend([(e.t(81.25), 7, 4, True), (e.t(81.375), 7, 4, True),
                   (e.t(81.375)+1, 7, 2, False), (e.t(81.75), 7, 2, True),
                   (e.t(81.875), 7, 2, True)])
for g in e.source.longs:
    if g.kind == 'GUIDE' and g.tick == e.t(81) and g.points[0][1] == 0:
        e.c.crushes.extend(trail(g))

# 10: keep the left hand up from the flick to the next tap while the
# right plays the run.
e.line(10, 0, 10.5, 3)
# 27: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(27.625, 0, 27.875)
e.line(27.625, 8, 27.875, 8)
# 34, 36, 50 and 60: sustain the flicks over the offbeats on the other
# side. Land on the next tap for that hand.
for m, x, y in ((34.25, 0, 1), (34.75, 0, 3), (36.25, 8, 9), (36.75, 8, 8), (50, 11, 12), (60, 4, 0)):
    e.line(m, x, m+0.25, y)
# 54 and 55: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x in ((54.5, 0), (55.5, 8)):
    e.line(m, x, m+0.5, x)
# 66: keep the right hand up from the flick to the next tap while the
# left takes the intervening tap.
e.line(66.25, 11, 66.5, 11)
# 66 and 67: carry the right-hand flicks to the next taps while the
# left hand takes the ground notes.
for m in (66.75, 67.25):
    e.line(m, 11, m+0.25, 11)
# 77, 78 and 79: sustain the slide releases over the long notes on the
# other side. Land on the next slide for that hand.
for m, x, y in ((77.5, 12, 8), (78, 12, 12), (78.5, 0, 0), (79.5, 12, 12)):
    e.line(m, x, m+0.25, y)
save(e, 462, 29)
