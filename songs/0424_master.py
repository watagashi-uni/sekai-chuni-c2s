"""インテグラル MASTER"""
from song import *
e = start()
e.ground()
e.flow()

# 33.9-35: a tap, a trace two keys on and a hold without a strike,
# within 0.08 s: the hand slides off its tap and stays.
for m, x, y, z in ((33.875, 7, 9, 12), (34.25, 5, 3, 0), (34.5, 7, 9, 12), (34.75, 5, 3, 0)):
    e.carry(m, x+1, (m+1/32, y), (m+1/16, z))

# 75.75: the left hand rests on the broad strip. The right one goes
# along the guide from its tap, across the field and back, twice.
e.follow(75.75, 13)

# 51: the shape that leads out of the last chord before the break.
e.outline(51.5, 9)

# 35, 37, 57.9 and 81.5: both hands are flicked off and nothing comes
# for three eighths or more. They stay up until their own next keys.
e.line(35, 2, 35.375, 2); e.line(35, 13, 35.5, 13)
e.line(37.125, 7, 37.375, 2); e.line(37.125, 13, 37.5, 13)
e.line(57.875, 3, 58.5, 3); e.line(57.875, 12, 58.5, 12)
e.line(81.5, 2, 82, 2); e.line(81.5, 7, 82, 13)
save(e, 424, 28)
