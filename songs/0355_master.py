"""白い雪のプリンセスは MASTER"""
from song import *
e = start()
# 26 and 50: the paired arcs open out to their next chord.
for m, x, y in ((26.25, 4, 8), (50, 0, 12)):
    e.line(m, x, m+.25, 0)
    e.line(m, y, m+.25, 12)
# 44-45: keep each slowing lane as one slide, with its
# quarter-measure steps and the original near-stop after release.

# 63-65 and 95-97: the hand beside the long curve rises
# and comes back to its own set of short taps.
for m, x, y in ((63.5, 0, 0), (64.5, 12, 12), (65.5, 0, 3),
                (95.5, 12, 12), (96.5, 0, 0), (97.5, 12, 7)):
    if m not in (64.5, 96.5):
        e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 70: a short hold starts 75 ms off the right slide.
# 77-79: keep the free arm up while the middle pinches in,
# then pass the lift to the hand released from the middle.
e.long(70.1875, 7).ex = True
e.long(79, 0).ex = True
e.line(77.75, 0, 79, 0)
e.line(79, 4, 79.25, 11)

# 99-105: the other hand stays on the long shake. Carry
# each cross-field up back to its next real strike.
for m, x, y in ((99.5, 0, 0), (100.5, 12, 12), (101.5, 0, 0),
                (103.5, 12, 7), (104.5, 0, 5), (105.5, 12, 7)):
    e.line(m, x, m+.25, y)
save(e, 355, 29)
