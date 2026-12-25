"""8.32 MASTER"""
from song import *
e = start()
# m31.75: follow the guide on the floor from the non-flick head.
e.ground()

# m31: restore the second branch from the shared strike.
e.c.lines = [l for l in e.c.lines if l.points[0][0] != e.t(31.75)]
e.cut(32, 11)
e.long(31.75, 5).air = 'AUL'
e.slide((31.75, 5, 6), (31.8125, 7, 5), (31.875, 8, 5),
        (31.9375, 9, 6), (32, 11, 5), ex=True, air='AUR')
# m51: one hand follows the small oscillations out of the
# shared tail. The next independent tap stays at 51.9375.
cells = (7, 7, 5, 7, 8, 5, 7, 8, 5, 7, 8, 4, 7, 9)
e.carry(51, 7, *((51 + i/16, x, 2 if x == 7 else 3) for i, x in enumerate(cells, 1)))

# m9: carry the lifts across the gap.
# Where only one hand lands, let the other finish in the air.
e.line(9, 0, 9.1875, 0)
e.line(9, 5, 9.1875)
e.line(13, 5, 13.1875)
e.line(13, 11, 13.1875, 12)
e.line(17, 0, 17.1875, 5)
e.kind(17, 11, 'CHR')
e.line(17, 11, 17.1875)
save(e, 629, 27)
