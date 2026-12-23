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
save(e, 325, 28)
