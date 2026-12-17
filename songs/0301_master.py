"""私の恋はヘルファイア MASTER"""
from song import *
e = start()
# m39, 43, 47, 51, 77, 81, 85, 89, 101 and 105. Each run
# has two quick pairs of swipes and a double finish. Lift on
# the first of each pair, then both together: 300 ms between
# successive lifts. Keep both attacks in each pair.
for m, a, b, side in ((77, 2, 13, 'L'), (81, 13, 2, 'R'),
                      (101, 7, 7, 'L'), (105, 7, 7, 'R')):
    other = 'R' if side == 'L' else 'L'
    e.air(m+5/12, a, 'AU'+side)
    e.air(m+.5, 7, '')
    e.air(m+2/3, b, 'AU'+other)

# m77, 81, 85 and 89. The opening double would need the
# same hands up again 200 ms later. As at 101 and 105, lift
# on the second double. Keep the entire curve through m77.
e.long(77, 14, end=True).air = ''
for m, k in ((81, 2), (85, 2), (89, 7)):
    e.air(m, k, '')

# m98.75. Right has the two gold swipes 300 ms apart. Left
# takes the middle tap and lifts as right starts the curve.
# m99.75. Keep that tail down for the following left lift.
e.air(98.75, 7, 'AUL')

# m45, 53, 83, 91, 107 and 109. The trembling arcs have a
# separate opposite hit before each change of hands.
# m118 and 120. The outside gold hits sit on the widening
# strip just as it jumps away. Keep the hits and both jumps.
save(e, 301, 31)
