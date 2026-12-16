"""千本桜 APPEND

Long notes that shake, swap sides, cross and part in a few ticks, frill or open toothed (12.5, 26.25, 43,
50.25, 67, 76.5, 77.5) are effects of the chart: kept as PJSK draws them."""
from song import *
e = start()
# 25.75, 49.75: critical traces 0.024 s after the notes beside them, along guides: the hand swipes on
for m, key, way in ((25.765625, 2, 'L'), (49.765625, 5, 'R'), (49.765625, 13, 'R')): n = e.note(m, key); n.kind, n.flick = 'FLK', way
# 44.5: the flick over the whole width with lines that fly off it to both sides, then half a bar of nothing
e.split(44.5, 1); e.air(44.5, 1, 'AUL'); e.air(44.5, 13, 'AUR'); e.burst(44.5)
save(e, 110, 31)
