"""クリスタルスノウ MASTER"""
from song import *
e = start()
# m16.75: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m17: the guide ends on a flick. Lift from the strip.
e.long(17, 5, end=True).air = 'AIR'

# m14: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(14, 0, 14.25, 4)
e.kind(14, 11, 'CHR')
e.line(14, 11, 14.25, 8)
e.line(20.75, 3, 21, 1)
e.line(20.75, 11, 21, 9)
e.line(28.75, 0, 29, 4)
e.line(28.75, 7, 29, 8)
e.line(40.25, 0, 40.5)
e.line(40.25, 11, 40.5)

# m4: stay on the right strip through the inward turn
# while the other hand keeps the long left curve.
e.follow(4.5, 12)

# 9, 10 and 11: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((9.25, 8, 9), (10.25, 3, 1), (11.25, 8, 9)):
    e.line(m, x, m+0.25, y)
# 12: keep the left hand up from the flick to the next tap while the
# right takes the two taps.
e.line(12.25, 3, 12.5, 0)
# 13: alternate the slide releases, starting on the left. Leave the
# long notes to the opposite hand.
for m, x, y in ((13.25, 3, 4), (13.75, 9, 11)):
    e.line(m, x, m+0.25, y)
# 20: keep the right hand up from the slide release to the next tap
# while the left follows the long note.
e.line(20, 11, 20.375, 13)
# 37, 39 and 51: sustain the flicks over the long notes on the other
# side. Land on the next hit for that hand.
for m, x, y in ((37, 0, 0), (37.5, 12, 12), (39, 0, 0), (39.5, 11, 11), (51, 9, 8)):
    e.line(m, x, m+0.25, y)
# 51: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(51.25, 0, 51.5, 0)

# 47-49: three gold centre hits turn right, left and right along
# short guides. Keep the outer offbeats in the other hand.
for m in (47, 48, 49):
    e.add('FLK', m + .75 + 1/96, 8 if m != 48 else 3, 5, flick='R' if m != 48 else 'L')
save(e, 593, 26)
