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

# 13: carry both slide releases to the right in parallel across the
# rest.
e.line(13, 0, 13.25, 5)
e.line(13, 8, 13.25, 12)
# 29: keep the right hand up from the slide release to the next slide
# while the left follows the long note.
e.line(29, 11, 29.5, 12)
# 44 and 52: alternate the flicks, starting on the left. Leave the
# offbeats to the opposite hand.
for m, x in ((44.25, 0), (52.25, 11)):
    e.line(m, x, m+0.25, x)
# 49 and 61-73: sustain the releases over the long notes on the other
# side. Land on the next tap for that hand.
for m, x, y in ((49+11/12, 0, 0), (61+11/12, 8, 8), (65+11/12, 8, 8), (67+11/12, 3, 5),
                (69+11/12, 5, 5), (73+11/12, 5, 5)):
    e.line(m, x, m+0.25, y)
# 56: hold both lifts up to the next chord.
e.line(56.5, 0, 56+11/12, 0)
e.line(56.5, 8, 56+11/12, 9)
# 57: alternate the flicks, starting on the right. Leave the offbeats
# to the opposite hand.
for m, x, y in ((57.25, 9, 11), (57.5, 0, 0), (57.75, 9, 11)):
    e.line(m, x, m+0.25, y)
# 78 and 86: alternate the slide releases, starting on the left. Leave
# the long notes to the opposite hand.
for m, x, y in ((78+11/12, 0, 0), (86+11/12, 11, 12)):
    e.line(m, x, m+0.25, y)
save(e, 301, 31)
