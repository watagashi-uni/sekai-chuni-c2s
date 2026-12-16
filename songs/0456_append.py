"""幾望の月 APPEND"""
from song import *
e = start()
# 11.5: a trace flicked up every 0.054 s in one place, wider and wider: the arm goes up once and stays up
# to the last of them, through plates that open the same way. The next note is half a second later.
e.clear(11.5, 11.95, ('FLK',))
e.add('CHR', 11.5, 9, 3, 'AIR'); e.line(11.5, 9, 11.9375)
e.crush(11.53125, 11.9375, 9, 3, height=2.5, cell2=5, w2=11, height2=6.5, every=1/32)
# 41.75: the same over a long note. Two SLIDEs meet in the middle: one hand keeps the one that goes on, the
# other goes up where its own ends, and both lift at 42.25.
e.clear(41.75, 42.25, ('FLK',))
e.line(41.75, 8, 42.25)
e.crush(41.78125, 42.21875, 7, 3, height=2.5, cell2=3, w2=10, height2=6.5, every=1/32)
# 43.75, 45.25: a narrow trace that creeps along its guide, a key and a bit every 0.11 s, while the other hand
# taps at the edge: the hand slides.
for m, cell in ((43.75, 4), (45.25, 0)):
    for i in range(8): e.cut(m+i/16, round(cell+(i+1)*4/3))
    e.slide((m, cell, 3), (m+7/16, cell+9, 3), ex=True)
save(e, 456, 33)
