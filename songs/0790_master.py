"""ピッコーン！！ MASTER"""
from song import *
e = start()
# m25.5: follow the guide on the floor from the non-flick head.
e.ground()
e.flow()

# m17: stay on the left through the trace head as the right lifts.
e.carry(17.75, 0, (17.75 + 4/384, 0, 7))

# m37: the up traces contract to the left while the right
# hand returns to tap. Stop inside the three keys left of the stairs.
e.clear(37.5, 37.76, kinds=('FLK',))
e.line(37.5, 13, 37.75, via=((37.625, 0, 11, 5),))
e.c.lines[-1].points[-1] = (e.t(37.75), 0, 3, 5, True)
# m53: leave a clear frame after the unjudged stationary tip
# for the real gold hold. Swipe out beside it on release.
e.restrike(53.1875, 7, hold=True)
e.long(53.1875, 7).ex = True
e.place(53.26, 9, 11, 2)

# m32.25: the guide ends on a flick. Lift from the strip.
e.long(32.25, 13, end=True).air = 'AUR'
e.long(33.5, 11, end=True).air = 'AUR'

# m13.75: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(13.75, 0, 14, 0)
e.line(13.75, 7, 14, 8)
e.line(21.5, 1, 21.75, 0)
e.line(21.5, 9, 21.75)

# m31.625: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.long(31.625, 9).ex = True
e.long(32.625, 0).ex = True
e.kind(41.625, 5, 'CHR')

# 50-52: the last dot of each 40 ms swipe continues the
# original directional trace, alternating sides six times.
for m in (50, 51, 52):
    e.flick(m+.25+1/48, 11, 'R')
    e.flick(m+.75+1/48, 3, 'L')

# 23: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(23.5, 4, 23.75, 3)

# 36-37: follow each stepped guide out to the wall, hold
# through the two dots there, then lift. The hand on the two
# centre taps sweeps the other way under the lift.
for m, x, direction in ((36, 4, 'L'), (36.5, 5, 'R'), (37, 4, 'L')):
    e.guide_up(m, x, m+.25, via=(m+.125, m+.1875))
    e.flicks(m+.25, 1/96, direction*3)
save(e, 790, 28)
