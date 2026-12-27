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

# 8, 9 and 34: hold both lifts up to the next chord.
for m, x, y in ((8, 3, 4), (8, 8, 8), (9, 3, 4), (9, 8, 8), (34, 0, 5), (34, 11, 8)):
    e.line(m, x, m+0.25, y)
# 12, 20 and 23: sustain the flicks over the offbeats on the other
# side. Land on the next hit for that hand.
for m, x, y in ((12, 3, 0), (20, 8, 11), (23.25, 11, 12)):
    e.line(m, x, m+0.25, y)
# 15 and 23: alternate the flicks, starting on the right. Leave the
# offbeats to the opposite hand.
for m, x, y in ((15, 11, 8), (23, 0, 4)):
    e.line(m, x, m+0.1875, y)
# 39: keep the right hand up from the flick to the next slide while the
# left follows the long note.
e.line(39.5, 12, 39.75, 9)
save(e, 174, 26)
