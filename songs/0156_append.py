"""Beat Eater APPEND"""
from song import *
from draft import bend
e = start()
# 22: the right tap of a pair leads left across three plain traces.
# Stay on the ground through all three rather than lifting over two.
line, = e.c.lines
assert line.points[0][0] == e.t(22)
e.c.lines.remove(line)
e.cut(22, 8)
e.cut(22.25, 1)
e.slide((22, 8, 4), (22.25, 0, 4))
# 25-29: traces mark the peaks of two pulsing guides. A finger can
# cover every peak by resting on the outside edge. Keep the pulse
# shapes instead of rubbing on every beat. The left starts on a trace,
# the right starts on a tap and flicks out on its last trace.
guides = [g for g in load_pjsk(sys.argv[1]).longs if g.kind == 'GUIDE' and g.tick in (e.t(25), e.t(27))]
assert len(guides) == 2
assert e.clear(25, 29.01, ('FLK',)) == 17
e.cut(27, 10)
for g in guides:
    left = g.tick == e.t(25)
    a = (g.tick, 0 if left else 7, 9)
    b = (g.last, 0 if left else 12, 4)
    pts = [(*a, True), *bend(a, b, g), (*b, True)]
    e.c.longs.append(Long('SLD', pts, ex=left, air='' if left else 'AUR'))
# 40.25: the unjudged branch mirrors the judged one to form a diamond.
# Keep both paths with a single press in the middle.
for l in e.c.longs:
    if l.tick == e.t(40.25) and max(q[1] for q in l.points) > 10:
        l.ex = True
# 48, 50, 52: a critical tap leads into an arc in six ticks. Follow
# that short guide from the tap, then keep the next arc's own head
# yellow as the finger slides back into it. Keep the middle strip
# running under both heads, held by the other hand.
for m, a, b, c in ((48, 0, 3, 3), (50, 11, 8, 8), (52, 0, 3, 4)):
    e.cut(m + .5, a)
    l = e.long(m + .515625, b)
    l.points.insert(0, (e.t(m + .5), a, 5, True))
    l.ex = True
    e.long(m + .765625, c).ex = True

# 17: hold both flicks up to the next chord.
e.line(17, 0, 17.25, 4)
e.line(17, 12, 17.25, 12)
save(e, 156, 28)
