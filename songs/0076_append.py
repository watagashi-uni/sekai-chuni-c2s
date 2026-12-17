"""セカイ APPEND"""
from song import *
e = start()
from draft import drawing, span
pjsk = load_pjsk(sys.argv[1])

# 30.1875, 38.1875: two curves start from one press and separate.
# Give the headless branch a yellow head, keeping both releases.
for l in e.c.longs:
    if l.tick in (e.t(30.1875), e.t(38.1875)) and l.last % 384 == 141:
        l.ex = True
# 32-35, 40-43: a plain tap leads to a critical trace four ticks later.
# The overlap lets the tap cover it in the draft, but the short guide
# points outwards. Follow it with a FLK on the trace's own keys.
for g in pjsk.longs:
    if g.kind == 'GUIDE' and e.t(32) <= g.tick < e.t(44) and g.last - g.tick == 4:
        e.add('FLK', g.last / 384, *span(*g.points[-1][1:3]))
# 37.25-38: three critical taps lead right over seven traces each.
# Keep the hand down along each guide, catching the last flick on the
# third tail. The next tap starts at the left while the other hand lands.
assert len(e.c.lines) == 3
e.c.lines.clear()
for m, a, w, b, v in ((37.25, 3, 5, 11, 5), (37.5, 1, 6, 9, 6), (37.75, 0, 5, 8, 5)):
    e.cut(m, a)
    e.cut(m + .25, b)
    e.slide((m, a, w), (m + .25, b, v), ex=True, air='AUR' if m == 37.75 else '')
# 47-48, 53-55: critical taps coincide with headless holds and one arc.
# Use the tap as the yellow head so each finger strikes just once.
for m, key in ((47.5, 8), (48.5, 4), (53.125, 12), (53.5, 11), (53.875, 9),
               (54.375, 4), (55.125, 0), (55.5, 1), (55.875, 3)):
    e.cut(m, key)
    e.long(m, key).ex = True
# 52: short unjudged strokes flash during the scroll change and form a
# figure in the break. Draw them as trails with no extra slide heads.
e.drop(52.296875, 4)
e.drop(52.375, 12)
ink = [l for l in pjsk.longs if e.t(52) <= l.tick < e.t(52.5) and not l.head and not l.end
       and (l.kind != 'GUIDE' or l.last - l.tick < 16)]
e.c.crushes.extend(drawing(ink))
save(e, 76, 28)
