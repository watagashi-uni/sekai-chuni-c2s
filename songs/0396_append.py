"""東京テディベア APPEND"""
from song import *
e = start()
# 5.25, 13.5: two long notes a side that are shaken to and fro, a notch every 0.05 and 0.016 s: an
# effect, kept as PJSK draws it.
# 46.5: the upright of the D (the bars say I D K) leant, its foot and the K's stem being rounded apart
l = e.long(46.5, 6); l.points.insert(1, (e.t(46.875) - 2, 5, 4, False))
# 52, 53, 92, 93: seams of two long notes that change sides, with a melody on the middle: one hand has
# all of it, so the key lies across the gap, 4 wide.
for m, key, cell in ((52.25, 3, 2), (52.5, 3, 2), (52.625, 3, 2), (53.25, 12, 10), (53.5, 12, 10), (53.625, 12, 10), (92.25, 3, 2), (92.5, 3, 2), (93.25, 12, 10), (93.5, 12, 10)):
    e.place(m, key, cell, 4)
# 58.25-58.875: five slides from the left edge to the right, 0.15 s each, every one flicked up: the
# hands take turns, so each has 0.29 s from one AIR to the next. The draft counted them as one hand's.
for m, key in ((58.375, 8), (58.5, 9), (58.625, 10), (58.75, 12)): e.long(m, key, end=True).air = 'AIR'
save(e, 396, 34)
