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

# 6, 14 and 18: bring each raised hand back on its next tap after the
# gap.
for m, x, y in ((6.5, 0, 3), (14.5, 12, 9), (18, 12, 9), (18.5, 0, 3)):
    e.line(m, x, m+0.125, y)
# 7 and 15: alternate the flicks, starting on the right. Leave the long
# notes to the opposite hand.
for m, x in ((7, 12), (15, 0)):
    e.line(m, x, m+0.25, x)
# 19: keep the left hand up from the flick to the next tap while the
# right follows the long note.
e.line(19, 0, 19.125, 5)
# 24 and 26: alternate the flicks, starting on the right. Leave the
# long notes to the opposite hand.
for m, x in ((24, 12), (26, 0)):
    e.line(m, x, m+5/24, x)
# 29: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(29+5/24, 0, 29.375, 0)
save(e, 272, 31)
