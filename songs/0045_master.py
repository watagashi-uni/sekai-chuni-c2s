"""39みゅーじっく！ MASTER"""
from song import *
e = start()
# 21 and 25: one hand lifts three times in a row, 0.23 s apart, on
# the inner, the outer and the inner key, while the other one plays
# the short holds and the last key opposite. All three lift.
for m, inner, outer in ((21.5, 6, 1), (25.5, 8, 13)):
    e.air(m, inner)
    e.air(m + .125, outer)

# 42.75 and 46.75: both hands go up on the last beat of the phrase,
# nothing follows until both come down on the gold pair.
e.kind(42.75, 2, 'CHR')
e.kind(46.75, 13, 'CHR')
for m in (42.75, 46.75):
    for x, y in ((2, 2), (13, 13)): e.line(m, x, m + .25, y)

# 7 and 16: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x, y in ((7.6875, 0, 4), (16.75, 8, 8)):
    e.line(m, x, m+0.1875, y)
# 42: carry the left slide release outwards to the next slide.
e.line(42, 5, 42.25, 0)
save(e, 45, 28)
