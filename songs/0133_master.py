"""悪魔の踊り方 MASTER"""
from song import *
e = start()
# m0-1.875. Keep the acceleration of the opening wave down to
# the four-tick oscillations. At m10.5 both hands are needed
# for the wide double up 189 ms later. Keep the centre hit down.

# m7 and 11. The free hand has repeated 24ths beside the
# short slides. Give the two fingers separate halves of each
# hit, approaching from the previous column, then mirror it.
for m in (7, 11):
    for i in range(4):
        x = (8 if m == 7 else 4) + (4 if m == 7 else -4)*(i % 2)
        for j in (0, 1):
            off = j if x in (4, 12) else 1-j
            e.place(m+i/8+(2+j)/24, x, x+2*off, 2)

# m15-38. Split the same 94 ms single-key repeats where the
# rhythm moves between columns. Keep both real double hits
# at m17, 20 and 24, and keep the up on the second hit at 38.5.
for m, steps in ((15, (11,)), (17, (8,)), (21, (18, 21)),
                 (36, (5, 8, 14)), (38, (2, 5, 8, 11))):
    for step in steps:
        t = e.t(m)+16*step
        a, b = [n for n in e.c.notes if n.tick in (t, t+16)]
        if m == 21 or m == 38 and step == 11:
            a, b = b, a
        a.width = a.width//2
        b.cell += a.width
        b.width -= a.width

# m50. The last pair of 24ths is only two keys across.
# Offset the gold hits one key each way for the two hands,
# then return to the original centre for the last accent.
e.place(50+20/24, 7, 6, 2)
e.place(50+21/24, 7, 8, 2)

# 9: both hands rise on the chord. Land the right on the tap and let
# the left finish in the air.
e.line(9+5/6, 0, 10)
e.line(9+5/6, 8, 10, 12)
# 11: carry the left flick outwards to the next tap.
e.line(11+7/12, 4, 11.75, 0)
# 19 and 23: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((19, 0, None), (19, 11, 8), (23, 0, 4), (23, 11, None)):
    e.line(m, x, m+0.125, y)
# 37: both hands rise on the chord. Land the left on the tap and let
# the right finish in the air.
e.line(37, 0, 37+5/24, 0)
e.line(37, 12, 37+5/24)
# 40: carry the right flick straight up to the next tap.
e.line(40.5, 12, 40.75, 11)
save(e, 133, 31)
