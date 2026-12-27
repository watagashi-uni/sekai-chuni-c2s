"""少女レイ MASTER"""
from song import *
e = start()

# m30.5: carry the lifts across the gap to the next keys.
e.line(30.5, 3, 30.75, 0)
e.line(30.5, 11, 30.75, 7)
e.line(31.5, 1, 31.75, 5)
e.line(31.5, 9, 31.75, 12)
e.line(34.5, 5, 34.75, 0)
e.line(34.5, 12, 34.75, 12)
e.line(35.5, 0, 35.75, 5)
e.line(35.5, 7, 35.75, 12)

# 30 and 31: alternate the flicks, starting on the left. Leave the long
# notes to the opposite hand.
for m, x, y in ((30, 0, 3), (31, 12, 9)):
    e.line(m, x, m+0.25, y)
# 32, 40, 52 and 83: alternate the slide releases, starting on the
# right. Leave the long notes to the opposite hand.
for m, x in ((32.75, 12), (40.75, 0), (52.25, 12), (83.25, 0)):
    e.line(m, x, m+0.25, x)
# 68-76: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x, y in ((68.25, 0, 0), (69.25, 0, 4), (72.25, 4, 0), (73.25, 12, 8), (74.25, 12, 12),
                (75.25, 8, 8), (76.25, 12, 8)):
    e.line(m, x, m+0.1875, y)
# 70: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(70.25, 0, 70.5, 0)
# 81 and 82: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x in ((81.25, 0), (82.25, 12)):
    e.line(m, x, m+0.1875, x)

# 64: the centre flicks switch hands. Lift the hand due to start the
# next arc first, giving it 200 ms to reach the edge. Mirror on the
# repeat.
e.air(64.125, 5, 'AUR')
e.air(64.625, 5, 'AUL')
save(e, 169, 27)
