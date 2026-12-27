"""blender MASTER"""
from song import *
e = start()
e.flow()

# m5-8: the left strip opens across the field, then keeps
# closing back to the centre. No new attack in the guide.
e.cut(5, 8)
e.follow(5, 0)

# m29.9583: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(29 + 23/24, 0, 30.125, 0)
e.line(29 + 23/24, 8, 30.125, 8)
e.line(30.25, 0, 30.375, 0)
e.kind(30.25, 8, 'CHR')
e.line(30.25, 8, 30.375, 8)
e.line(30 + 7/12, 0, 30 + 17/24, 5)
e.line(30 + 7/12, 8, 30 + 17/24)
e.line(30 + 23/24, 11, 31.125, 11)
e.kind(31 + 5/24, 0, 'CHR')
e.line(31 + 5/24, 0, 31 + 1/3, 0)
e.kind(31 + 5/24, 8, 'CHR')
e.line(31 + 5/24, 8, 31 + 1/3)
e.line(31 + 17/24, 3, 31.875, 0)
e.line(31 + 17/24, 11, 31.875, 11)
e.kind(32 + 5/24, 0, 'CHR')
e.line(32 + 5/24, 0, 32 + 1/3)
e.kind(32 + 5/24, 11, 'CHR')
e.line(32 + 5/24, 11, 32 + 1/3, 11)

# m1: the centre stays covered as the guide pulses outward.
e.kind(1, 7, 'CHR')
e.follow(1, 7)
# m47-53: each slow turn stays on its own side. Keep the
# intervening taps separate, including the return at m54.
for m, x, points in (
    (47.5, 0, ((47.75, 3, 4), (48, 5, 4), (48.25, 3, 4))),
    (49.25, 12, ((49.5, 7, 4), (49.75, 11, 4), (50, 8, 4))),
    (51.25, 0, ((51.5, 5, 4), (51.75, 1, 4), (52, 4, 4))),
    (53.25, 12, ((53.5, 7, 4), (53.75, 11, 4))),
):
    e.kind(m, x, 'CHR')
    e.carry(m, x, *points)

# m36.7083: a preceding touch can trigger these heads early.
# Keep their positions and protect each attack with a gold head.
e.kind(36 + 272/384, 5, 'CHR')
e.kind(36 + 320/384, 4, 'CHR')

# 30 and 34: bridge the right release and the later left up
# over the partner's arc. The second landing moves inwards.
e.line(34 + 23/24, 0, 35.125, 5)
save(e, 404, 27)
