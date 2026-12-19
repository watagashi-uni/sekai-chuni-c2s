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
save(e, 300, 30)
