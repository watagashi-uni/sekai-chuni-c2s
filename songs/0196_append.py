"""オーダーメイド APPEND"""
from song import *
e = start()
# 13 and 13.48: two short swipes run outwards just after the two
# distinct releases. Keep both FLK pairs in their original directions.

# 14.375 and 34-34.375: a critical tap starts each headless strip.
# Make it the gold head, keeping the separate short holds and the curve.
for m, key in [(14.375, 1)] + [(34 + i/8, 4*i + 1) for i in range(4)]:
    e.cut(m, key)
    e.long(m, key).ex = True

# 24.625: after lifting at 24.5, land on the gold trace and follow the
# guide to the right on the ground. The straight strip ends underneath
# at 24.75. The two traces past that crossing still need a finger.
line, = e.c.lines
assert line.points[0][0] == e.t(24.625)
e.c.lines.remove(line)
e.cut(24.625, 4)
e.cut(24.875, 11)
# Travel faster through the two-step gap at the crossing. Keep both
# ends in place and one width through the whole motion.
e.glide(6, (24.625, 1), (24 + 16/24, 2), (24 + 17/24, 3),
        (24 + 19/24, 7), (24 + 20/24, 8), (24.875, 9), ex=True)
# 24.708: show the crossing trace only on the moving strip.
straight = e.long(24.5, 8)
straight.points = [q for q in straight.points if q[0] != e.t(24 + 17/24)]

# 16: bring both hands in from the outer hold releases to the narrower
# chord.
e.line(16, 0, 16.125, 4)
e.line(16, 12, 16.125, 9)
save(e, 196, 24)
