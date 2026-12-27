"""Hello,world! MASTER"""
from song import *
e = start()
# 15: alternating ups leave one hand to play the middle.
# 41-45: land on the next outside hit before the long arcs.
for m, x, y in ((15.125, 1, 1), (15.375, 13, 13), (15.625, 1, 1),
                (41, 13, 13), (43, 1, 1), (45, 13, 9)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 65-68: keep the original repeated presses rather than holding
# through them. Join only the last up of each side to the return
# chord, then alternate above the centre taps in 67 and 68.
for m, x, y in ((65.75, 1, 1), (66.75, 13, 9), (67, 1, 5),
                (67.25, 13, 9), (67.5, 1, 5), (67.75, 13, 13),
                (68, 1, 1), (68.25, 13, 13)):
    e.kind(m, x, 'CHR')
    e.line(m, x, m+.25, y)

# 17 and 21: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((17, 12), (21, 0)):
    e.line(m, x, m+0.25, x)
# 37 and 38: hold both lifts up to the next chord.
for m, x, y in ((37.25, 0, 4), (37.25, 8, 12), (38.25, 4, 0), (38.25, 12, 8)):
    e.line(m, x, m+0.25, y)
# 50, 52 and 60: sustain the flicks over the long notes on the other
# side. Land on the next tap for that hand.
for m, x in ((50.125, 12), (52.875, 12), (60.875, 0)):
    e.line(m, x, m+0.375, x)
# 55 and 63: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((55.375, 8, 12), (63.375, 4, 0)):
    e.line(m, x, m+0.375, y)
save(e, 184, 29)
