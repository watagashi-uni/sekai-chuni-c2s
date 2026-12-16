"""地球最後の告白を APPEND"""
from song import *
e = start()
# 49.375, 50.375: the free hand comes over the note held; a key of it showed beside that, now two do
for m, cell in ((49.375, 6), (49.5, 6), (50.375, 4), (50.5, 4)): e.place(m, cell+3, cell, 6)
# 53.5, 54.5, 55.5: thirteen traces 1/48 apart to and fro over half the field -> one scrub, left and right, 1/16 a stroke
for m, cell in ((53.5, 0), (54.5, 8), (55.5, 0)):
    e.clear(m, m+.26, ('FLK',), (cell, cell+8))
    for i in range(5): e.add('FLK', m+i/16, cell+(0 if i%2 else 2), 6, flick='L' if i%2 else 'R')
# 61.125, 61.25: the right hand goes up with the first, the left with the second
e.air(61.125, 14, 'AUR')
# 90.5-90.875: full width four times, 0.16 s apart, and the slides right after: up only with the last
for n in e.c.notes:
    if e.t(90.5) <= n.tick < e.t(90.875): n.air = ''
save(e, 154, 33)
