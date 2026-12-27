"""ステラ MASTER"""
from song import *

e = start()
# m15: keep both diamonds at their original widths.
# m29-30: the returning hand crosses the next pickup; use the
# protected heads from the draft. m89-92: keep every oscillation.

# 21 and 25: carry the left-hand flicks to the next taps while the
# right hand takes the offbeats.
for m in (21.375, 25.375):
    e.line(m, 0, m+0.375, 4)
# 63, 67 and 83: sustain the slide releases over the long notes on the
# other side. Land on the next hit for that hand.
for m, x in ((63.75, 0), (67.75, 12), (83.25, 8), (83.5, 4)):
    e.line(m, x, m+0.25, x)
# 69 and 85: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((69.875, 12), (85.875, 0)):
    e.line(m, x, m+0.25, x)
# 79 and 83: carry the left-hand flicks to the next slides while the
# right hand takes the long notes.
for m, x in ((79.5, 0), (83, 4)):
    e.line(m, x, m+0.25, x)
# 95: keep the left hand up from the flick to the next tap while the
# right takes the intervening tap.
e.line(95, 0, 95.25, 0)
# 97 and 99: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((97, 0, 4), (97.375, 8, 8), (99.375, 0, 4)):
    e.line(m, x, m+0.25, y)
save(e, 64, 30)
