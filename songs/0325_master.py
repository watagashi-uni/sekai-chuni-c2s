"""豚になってyeah yeah MASTER"""
from song import *
e = start()
# 18, 27, 46 and 50: both hands are flicked up over a rest
# with nothing to play. They stay up and land together on
# the next pair.
for m, x, y, n in ((18+1/12, 0, 1, 18.375), (18+1/12, 11, 9, 18.375),
                   (27, 0, 0, 27.25), (27, 7, 12, 27.25),
                   (46.25, 0, 5, 46.5), (46.25, 8, 11, 46.5),
                   (50.25, 0, 5, 50.5), (50.25, 8, 11, 50.5)):
    e.line(m, x, n, y)

# 56: all three closing traces run left along the guide.
e.note(56+5/12, 8).flick = 'L'

# 19, 21 and 50: bring each raised hand back on its next tap after the
# gap.
for m, x in ((19.125, 12), (19.375, 0), (21.125, 0), (21.375, 12), (50.875, 0)):
    e.line(m, x, m+0.125, x)
# 45: alternate the flicks, starting on the left. Leave the long notes
# to the opposite hand.
for m, x, y in ((45.625, 0, 0), (45.875, 12, 11)):
    e.line(m, x, m+0.125, y)
# 51: carry the right slide release straight up to the next tap.
e.line(51.25, 12, 51.375, 12)
save(e, 325, 28)
