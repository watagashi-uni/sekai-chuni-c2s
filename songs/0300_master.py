"""ザムザ MASTER"""
from song import *

e = start()
# m37.9375-39.625: keep the continuous waves with a step at
# each handoff and all of the taps at the sides.
# m48 and 52: every outside hit changes sides, so the three
# centre ups also alternate hands. In the m50 and 54 variants
# the first two ups belong to the same hand; keep the later one.
for m in (48, 52):
    for beat in (11, 13):
        e.air(m + beat/16, 7, 'AIR')
save(e, 300, 30)
