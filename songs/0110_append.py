"""千本桜 APPEND

Long notes that shake, swap sides, cross and part in a few ticks, frill or open toothed (12.5, 26.25, 43,
50.25, 67, 76.5, 77.5) are effects of the chart: kept as PJSK draws them."""
from song import *
e = start()
# 25.75, 49.75: critical traces 0.024 s after the notes beside them, along guides: the hand swipes on
for m, key, way in ((25.765625, 2, 'L'), (49.765625, 5, 'R'), (49.765625, 13, 'R')): n = e.note(m, key); n.kind, n.flick = 'FLK', way
# 44.5: the flick over the whole width with lines that fly off it to both sides, then half a bar of nothing
e.split(44.5, 1); e.air(44.5, 1, 'AUL'); e.air(44.5, 13, 'AUR'); e.burst(44.5)

# 23 and 49: follow the release to the left. At 49.25 the tap
# on the right sends its own hand left at the same time.
for m in (23.25, 49.25):
    e.flow(m, m+1/32)

# 42: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(42.5, 4, 42.75, 0)
e.line(42.5, 8, 42.75)
# 69, 70 and 71: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((69.125, 4, 5), (69.625, 7, 8), (70.125, 4, 5), (71.125, 7, 8), (71.625, 4, 5)):
    e.line(m, x, m+0.1875, y)

# 18.25: at the crossing one hand can hold both curves. Lift the
# other off the two-key critical up trace at the waist. Keep both
# original loops and the final release.
f = e.note(18.25, 7, ('FLK',))
f.kind, f.flick, f.air = 'CHR', '', 'AIR'
save(e, 110, 31)
