"""とうほう☆ワンダーランド APPEND"""
from song import *
e = start()
# 7: two hits at the edges and, 8 ticks later, two long notes in the middle that the hands are swept
# into over traces: one SLIDE a hand, from the hit in to the middle and back out to its own side
for key, way in ((0, -1), (11, 1)):
    l = next(l for l in e.c.longs if e.t(7) < l.tick < e.t(7.03) and (l.at(e.t(7.5))[0] - 6) * way > 0)
    e.cut(7, key)
    l.points = [(e.t(7), key, 5, True), (e.t(7)+8, 6, 5, True)] + [q for q in l.points[1:] if q[0] > e.t(7)+16]
    l.ex = True
# 45: the scroll stops on a word, made of long notes nobody judges a tick or two long. Not drawn: a row is
# one tick there, at 16 times the speed, and a ribbon across is never less than a tick, so it would lean
# 56: eighths that only narrow in their last tick, for the look: HOLDs
for i in range(8):
    if i % 3 == 2: continue
    l = e.long(56+i/8, 12); l.kind, l.points = 'HLD', [l.points[0], (l.last, *l.points[0][1:])]
# 87: critical traces a lane or two apart along a guide from the hit: the hand stays down and goes
# with them, a narrow SLIDE, no AIR line (nothing is flicked)
e.c.lines = []; e.cut(87, 5); e.cut(87.75, 8)
e.slide((87, 4, 4), (87.125, 7, 3, False), (87.25, 7, 3), (87.3125, 8, 3), (87.375, 7, 3), (87.4375, 5, 3), (87.5, 7, 3), (87.625, 7, 3), (87.75, 7, 3), ex=True)
save(e, 623, 32)
