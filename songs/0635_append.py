"""ありのままのストーリーを APPEND"""
from song import *
from draft import drawing
e = start()
pjsk = load_pjsk(sys.argv[1])
# 0.5-1: plain traces step across the guide, only the last flicks
# up. Follow the line from a yellow head and lift at the right edge.
line, = e.c.lines
assert line.points[0][0] == e.t(.5)
e.c.lines.remove(line)
e.cut(.5, 0)
e.cut(1, 13)
e.slide((.5, 0, 3), (1, 13, 3), ex=True, air='AIR')
# 12.75: both outer slides lift together with a trace in the middle.
# The hands already lift, so omit the extra rub. compare.py lists
# the middle trace because neither outside end spans it.
e.cut(12.75, 6)
# 23-30, 35-36: the held side overlaps the chord. Leave room for
# the other fingers by keeping the original width of each strip.
# 50.14, 50.64: the short unjudged flashes on the two strips are
# part of the picture. Draw them as trails like the figures at 58-61.
ink = [l for l in pjsk.longs if e.t(50) < l.tick < e.t(51)
       and l.kind != 'GUIDE' and not l.head and not l.end]
assert len(ink) == 4
e.c.crushes.extend(drawing(ink))
# 55.625: the upward trace is exactly the unjudged tail, so lift there.
e.cut(55.625, 10)
e.long(55.625, 10, end=True).air = 'AIR'
# 69.5, 71.5: the paired critical taps are the heads of the crossing
# arcs. Use yellow heads so each pair starts with just two presses.
for m, keys in ((69.5, (9, 13)), (71.5, (0, 4))):
    for key in keys:
        e.cut(m, key)
        e.long(m, key).ex = True
# 73.75: over the next nine ticks the two hands sweep back out
# through a wide trace and two pairs. Carry the converging strips
# back to the edges and let the flicking hand lift after the sweep.
assert e.clear(73.75, 73.8, ('FLK',)) == 4
for key, a, b, c in ((0, 3, 1, 0), (12, 8, 9, 12)):
    l = e.long(73.5, key)
    t = l.last
    l.points.extend([(t + 3, a, 5, False), (t + 6, b, 6, False), (t + 9, c, 4, True)])
# 76.9: the five adjacent traces carry the hand left across the
# field after the narrow strip. Keep the swipe free of a new head.
e.swipe(76 + 346/384, 12, 'L')

# 32: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(32, 11, 32.375, 7)
# 38 and 39: hold both flicks through the rest. Only the side with a
# new hit needs to land.
for m, x, y in ((38, 0, 0), (38, 12, None), (39, 0, None), (39, 12, 12)):
    e.line(m, x, m+0.25, y)
# 46: keep the left hand up from the slide release to the next tap
# while the right follows the long note.
e.line(46.75, 0, 47, 0)
# 47: keep the right hand up from the slide release to the next tap
# while the left takes the intervening tap.
e.line(47.25, 11, 47.625, 8)
# 48: keep the right hand up from the flick to the next tap while the
# left follows the long note.
e.line(48.25, 11, 48.5, 8)
# 51, 53 and 61: alternate the slide releases, starting on the right.
# Leave the long notes to the opposite hand.
for m, x, y in ((51, 12, 11), (53, 0, 0), (61, 8, 8)):
    e.line(m, x, m+0.375, y)
save(e, 635, 28)
