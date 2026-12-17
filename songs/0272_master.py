"""ジェヘナ MASTER"""
from song import *
e = start()
# m11 and 25. The outer hits switch sides. Each hand can
# take its own centre lift with 469 ms to the next one.

# m29-31, 40, 54, 60 and 71-73. The 24th pickups repeat on
# the same keys in 78 ms, often with a new slide or chord.
# Use adjacent halves from the inside out. The three-key
# pickup at 40.958 borrows one key on the inside.
for m, step, x in ((29, 20, 7), (29, 23, 5), (31, 20, 12),
                   (40, 23, 0), (54, 20, 5), (60, 5, 12),
                   (60, 11, 0), (60, 17, 5), (71, 23, 0),
                   (72, 23, 0), (73, 23, 12)):
    for i in (0, 1):
        e.place(m+(step+i)/24, x, x+2*(i if x >= 7 else 1-i), 2)

# m37. Alternate through the four centre doubles, starting
# each pair opposite the preceding outside gold hit.
for i in range(4):
    for j in (0, 1):
        e.place(37+i/8+(j+1)/24, 7, 8 if i%2 == j else 5, 3)

# m69. The full strip narrows to two keys and flicks up.
# Sustain that up to the bar line, still leaving a bar clear
# before the outside pair. No repeated ups in the break.
e.long(69, 7).ex = True
e.line(69+5/24, 7, 70)
save(e, 272, 31)
