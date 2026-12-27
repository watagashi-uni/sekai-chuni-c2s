"""告白 APPEND"""
from song import *
from draft import path
e = start()
# 1, 35.25: each tap leads through a trace to an overlapping slide
# head in twelve ticks. Keep the tap's colour and follow the guide
# into the original curve without three separate strikes.
for m, a, b, x, w in ((1, 8, 9, 11, 3), (35.25, 5, 7, 8, 8)):
    n = e.note(m, a)
    e.cut(m, a)
    e.cut(m + 6/384, b)
    l = e.long(m + 12/384, x)
    l.points[:0] = [(n.tick, a, w, True), (n.tick + 6, b, w, False)]
    l.ex = n.kind == 'CHR'
# 3: a swipe from the previous tail reaches the next slide after
# 0.048 s. Protect its head without removing the leftward FLK.
e.long(3.03125, 3).ex = True
# 10.625 and 23.625: plain taps turn back over a line of traces.
# The next two lines at 23.75 and 23.875 are separate groups of
# three traces moving right. Follow each path on the floor, keeping
# the two left taps at either end of the first line separate.
# 39: the last guide is stationary. Hold the centre under all five
# traces. None of these guides starts with an upward flick.
guides = [g for g in load_pjsk(sys.argv[1]).longs if g.kind == 'GUIDE'
          and g.tick in {e.t(m) for m in (10.625, 23.625, 23.75, 23.875, 39)}]
assert len(guides) == len(e.c.lines) == 5
e.c.lines.clear()
for g in guides:
    pts = path(g)
    for t, x, w, _ in (pts[0], pts[-1]):
        e.cut(t/384, x)
    if g.tick == e.t(39):
        e.hold(39, g.last/384, 7, 2, ex=True)
    else:
        e.c.longs.append(Long('SLD', pts, ex=g.tick >= e.t(23.75)))
assert e.clear(23.75, 24, ('FLK',)) == 2
# 12.375: the two wide-spaced pairs are each within one hand.
# Keep the staggered presses and the original fan.

# 14: bring each raised hand back on its next tap after the gap.
for m, x, y in ((14.375, 11, 8), (14.5, 0, 4), (14.625, 11, 7), (14.875, 11, 11)):
    e.line(m, x, m+1/12, y)
save(e, 662, 27)
