"""初音ミクの激唱 MASTER"""
from song import *
e = start()
# 98-99.25: six full-width flicks frame groups of three taps 75 ms
# apart. Lift on the opening and closing hits. In between, the hands
# have to alternate across the field, so keep the four accents down.
for m in (98.25, 98.5, 98.75, 99): e.air(m, 8, '')
# The O at 25, the X at 27 and 103.25 and the helix at 85.25-86.75
# follow the original paths, as do the shakes at 38, 53 and 122-126.

# m121.25: lift from the last gold accent of the roll. Leave
# the second half of the rest free before the shaking strips.
e.line(121.25, 8, 121.75)
save(e, 131, 35)
