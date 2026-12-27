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

# 16-22 and 96-102: a gold tap travels through one trace onto
# the headless arc 37 ms later. One press, preserving the arc.
for m in (16, 18, 20, 22, 96, 98, 100, 102):
    left = m in (16, 18, 100, 102)
    e.carry(m+.875, 9 if left else 5, (m+57/64, 5, 6),
            (m+58/64, 3 if left else 8, 5))
# 48-50: two inward strokes beside the other hand's lift.
for m in (48, 49, 50):
    e.flow(m+.625, m+.75)

# 17-21 and 97-101: sustain the slide releases over the long notes on
# the other side. Land on the next tap for that hand.
for m, x, y in ((17.25, 9, 9), (19.25, 9, 11), (21.25, 0, 0), (97.25, 0, 0), (99.25, 0, 0),
                (101.25, 9, 9)):
    e.line(m, x, m+0.25, y)
# 17-21 and 97-101: sustain the slide releases over the offbeats on the
# other side. Land on the next slide for that hand.
for m, x, y in ((17.5, 0, 4), (21.5, 12, 7), (97.5, 12, 7), (101.5, 0, 4)):
    e.line(m, x, m+0.25, y)
# 80, 83 and 85: hold both flicks up to the next chord.
for m, x, y in ((80.875, 0, 3), (80.875, 9, 11), (83.875, 1, 0), (83.875, 8, 9), (85.875, 0, 0),
                (85.875, 8, 11)):
    e.line(m, x, m+0.25, y)
save(e, 396, 34)
