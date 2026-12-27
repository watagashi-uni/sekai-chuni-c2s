"""CIRCUS PANIC!!! MASTER"""
from song import *
e = start()
# m12.458. The outside tap swaps sides, so the two centre
# flicks use opposite hands. Left is free again at 12.75.
e.air(12 + 11/24, 7)

# m35-37. Four flicks travel out on the same hand in each bar.
# Leave the middle two down and lift at both ends of the run.

# m44 and 46. Right takes the first flick opposite the left tap.
# Left then flicks the centre while right returns for the side tap.
# As at 42, the second pair follows a quarter of a bar later.
e.air(44.125, 10, 'AUR')
e.air(46.125, 13)

# m51-55. The narrow centre hits are real taps in the notches of
# the moving strip. Their gold heads protect them from the return.

# 9: alternate the flicks, starting on the left. Leave the offbeats to
# the opposite hand.
for m, x, y in ((9.25, 1, 4), (9.5, 7, 8), (9.75, 4, 4)):
    e.line(m, x, m+5/24, y)
# 41: hold both slide releases up to the next chord.
e.line(41.75, 0, 42, 0)
e.line(41.75, 8, 42, 9)
# 49: sustain the central flick over the rest and land on the tap.
e.line(49.75, 7, 50, 0)
save(e, 408, 32)
