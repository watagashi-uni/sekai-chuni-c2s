"""いーあるふぁんくらぶ APPEND"""
from song import *
e = start()
# 16.125 and 24.125: the two traces move in from an edge. Keep
# the tap and both FLKs, pointing along the guide towards the centre.
for m, key, key2, way in ((16.125, 9, 7, 'L'), (24.125, 3, 5, 'R')):
    e.note(m + .0625, key, ('FLK',)).flick = way
    e.note(m + .125, key2, ('FLK',)).flick = way
# 43.5, 61.5: the longer branch of the fork has no head of its own.
# Catch it with the same press as the short arc and keep both lifts.
for m, key in ((43.5, 10), (61.5, 1)):
    e.long(m + 1, key, end=True).ex = True
# 47.5, 49: a plain tap moves one lane every eighth while the other
# hand holds a pair. Follow both guides on the ground, with no rubs
# at 47.5 or lift over the three intermediate traces at 49.
line, = e.c.lines
assert line.points[0][0] == e.t(49)
e.c.lines.remove(line)
e.cut(47.5, 8)
e.cut(47.625, 9)
e.cut(47.75, 11)
e.slide((47.5, 8, 3), (47.75, 11, 2))
e.cut(49, 0)
e.cut(49.5, 5)
e.slide((49, 0, 3), (49.5, 5, 3))
# 56.5-56.75: the inner taps overlap the held keys by one cell.
# Keep the separate taps and both holds at their original widths.
# 72.125: the final guide carries the held finger across two traces
# to a right flick. Continue the arc to that lift and let the left
# hand strike its own half. The two guide edges are now redundant.
assert len(e.c.crushes) == 2 and all(z.tick == e.t(72.125) for z in e.c.crushes)
e.c.crushes.clear()
e.cut(72.1875, 6)
e.cut(72.25, 9)
l = e.long(72.125, 4, end=True)
l.points.extend([(e.t(72.1875), 5, 7, False), (e.t(72.25), 8, 8, True)])
l.air = 'AUR'
save(e, 174, 26)
