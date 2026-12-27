"""ザムザ MASTER"""
from song import *

e = start()
# m37.9375-39.625: four separate arcs. Keep the attacks on
# either side of the centre line and all the outside taps.
# m48 and 52: every outside hit changes sides, so the three
# centre ups also alternate hands. In the m50 and 54 variants
# the first two ups belong to the same hand; keep the later one.
for m in (48, 52):
    for beat in (11, 13):
        e.air(m + beat/16, 7, 'AIR')

# 4: keep the right hand up from the flick to the next tap while the
# left takes the two taps.
e.line(4.6875, 12, 4.9375, 11)
# 28: alternate the flicks over the rests, starting on the right.
for m, x in ((28.0625, 8), (28.25, 0), (28.4375, 13), (28.625, 5)):
    e.line(m, x, m+0.125, x)
# 29-34: sustain the flicks over the long notes on the other side. Land
# on the next tap for that hand.
for m, x in ((29.9375, 12), (30.4375, 0), (33.9375, 0), (34.4375, 12)):
    e.line(m, x, m+0.1875, x)
# 48-54: bring each raised hand back on its next tap after the gap.
for m, x, y in ((48, 11, 8), (50.8125, 4, 0), (52, 0, 4), (54.8125, 8, 12)):
    e.line(m, x, m+0.125, y)
# 50 and 54: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x in ((50.9375, 8), (54.9375, 4)):
    e.line(m, x, m+0.1875, x)
save(e, 300, 30)
