"""少女レイ APPEND"""
from song import *
from draft import path, span, stroke
e = start()
pjsk = load_pjsk(sys.argv[1])
# 8.75: the first rightward swipe reaches the hold 0.05 s after a
# FLK. Protect its head while keeping the short swipe.
e.long(8.75, 12).ex = True
# 28.125 and 28.625: two brief streaks on each held pair. Follow
# their centres with trails so the marks do not add more presses.
for g in pjsk.longs:
    if e.t(28) < g.tick < e.t(29) and not g.head and not g.end and g.kind != 'GUIDE':
        a, b = g.points
        e.c.crushes.append(stroke(a[0], a[1] + a[2]/2, b[0], b[1] + b[2]/2))
# m43-47: the centre hold splits into two trace paths. Keep
# the left hand down and add only the right one on gold.
# Separate the centre points by one tick to keep both paths.
# At m45.875 the skip changes neither finger's position.
# The following three links on each side also need no taps.
stem = e.long(43, 7)
stem.kind = 'SLD'
for key in (3, 11):
    l = e.long(45.875, key)
    arm = next(s for s in e.c.longs if s.tick == e.t(44.625)
               and s.points[-1][1] == key)
    arm.points[-1:] = l.points
    e.c.longs.remove(l)
    for m in (46.25, 46.5, 46.75):
        link = e.long(m, key)
        assert arm.points[-1][:3] == link.points[0][:3]
        arm.points.append(link.points[-1])
        e.c.longs.remove(link)
    if key == 3:
        stem.points[-1] = (arm.tick-1, 5, 6, True)
        stem.points.extend(arm.points[1:])
        e.c.longs.remove(arm)
    else:
        arm.ex = True
# 47.625, 48.625: the tap crosses the held centre, just as in PJSK.
# 63.25-63.75: four vertical guides run from the taps to four upward
# traces. Hold the middle pair, add both edges and lift all together.
for key in (0, 4, 8, 12):
    m = 63.25 if key in (4, 8) else 63.5
    e.cut(m, key)
    e.cut(63.75, key)
    e.hold(m, 63.75, key, 4, air='AIR')
# 64.25: plain traces follow a guide right and back before lifting.
# 65.25: the next guide mirrors the other hand's long curve, meeting
# it in the middle on the last traces. Use grounded yellow slides
# for both paths and keep the original tap beside the first turn.
line, = e.c.lines
assert line.points[0][0] == e.t(64.25)
e.c.lines.remove(line)
e.cut(64.25, 0)
e.cut(64.75, 0)
assert e.clear(65.25, 66.5, ('FLK',)) == 3
for g in pjsk.longs:
    if g.kind == 'GUIDE' and g.tick in (e.t(64.25), e.t(65.25)):
        e.c.longs.append(Long('SLD', path(g), ex=True, air='AIR' if g.tick == e.t(64.25) else ''))
# 69-82: critical taps mark the headless holds and arcs. Give each
# a single yellow head, keeping the taps on top at 78-79 and 82-83.
for g in pjsk.longs:
    if g.kind == 'GUIDE' or g.head or g.tick < e.t(69):
        continue
    a, w = span(*g.points[0][1:3])
    n = e.note(g.tick/384, a, ('CHR',))
    assert n.width == w and n.cell == a and not n.air
    e.c.notes.remove(n)
    e.long(g.tick/384, a).ex = True

# 10 and 12: carry the left-hand flicks to the next taps while the
# right hand takes the long notes.
for m in (10.5, 12.5):
    e.line(m, 0, m+0.25, 0)
# 12 and 71: carry the right-hand flicks to the next taps while the
# left hand takes the offbeats.
for m in (12, 71.25):
    e.line(m, 12, m+0.25, 12)
# 14, 33 and 50: alternate the slide releases, starting on the right.
# Leave the long notes to the opposite hand.
for m, x in ((14.5, 12), (33, 0), (50.25, 11)):
    e.line(m, x, m+0.25, x)
# 42 and 59: alternate the flicks, starting on the left. Leave the
# ground notes to the opposite hand.
for m, x, y in ((42, 0, 0), (59.25, 11, 12)):
    e.line(m, x, m+0.375, y)
save(e, 169, 27)
